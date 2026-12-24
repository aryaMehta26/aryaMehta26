// Kills a real StrataDB process mid-write with SIGKILL, reopens the data directory and checks
// that every write the database acknowledged is still there. Prints the outcome as JSON.
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"log"
	"math/rand/v2"
	"os"
	"os/exec"
	"strings"
	"sync"
	"time"

	strata "github.com/aryaMehta26/StrataDB"
)

const writers = 8

func value(key string) string { return "value-of-" + key }

// child writes until it is killed. A key is printed only after Put returns, so a printed key is an acknowledged write.
func child(dir string) {
	db, err := strata.Open(dir, strata.Options{MemtableBytes: 64 << 10})
	if err != nil {
		log.Fatal(err)
	}
	var wg sync.WaitGroup
	for w := range writers {
		wg.Go(func() {
			for i := 0; ; i++ {
				key := fmt.Sprintf("w%d-%08d", w, i)
				if err := db.Put(key, []byte(value(key))); err != nil {
					log.Fatal(err)
				}
				os.Stdout.WriteString(key + "\n")
			}
		})
	}
	wg.Wait()
}

func main() {
	if len(os.Args) == 3 && os.Args[1] == "child" {
		child(os.Args[2])
		return
	}
	dir, err := os.MkdirTemp("", "crash")
	if err != nil {
		log.Fatal(err)
	}
	defer os.RemoveAll(dir)

	cmd := exec.Command(os.Args[0], "child", dir)
	cmd.Stderr = os.Stderr
	out, err := cmd.StdoutPipe()
	if err != nil {
		log.Fatal(err)
	}
	if err := cmd.Start(); err != nil {
		log.Fatal(err)
	}
	time.AfterFunc(time.Duration(1000+rand.IntN(2000))*time.Millisecond, func() { cmd.Process.Kill() })

	var acked []string
	for r := bufio.NewReader(out); ; {
		line, err := r.ReadString('\n')
		if err != nil {
			break // the process is dead and the pipe is drained
		}
		acked = append(acked, strings.TrimSpace(line))
	}
	err = cmd.Wait()
	if err == nil || err.Error() != "signal: killed" {
		log.Fatalf("the writer stopped before it was killed: %v", err)
	}
	if len(acked) == 0 {
		log.Fatal("no write was acknowledged before the kill")
	}

	start := time.Now()
	db, err := strata.Open(dir, strata.Options{})
	if err != nil {
		log.Fatalf("recovery failed: %v", err)
	}
	took := time.Since(start)
	lost := 0
	for _, key := range acked {
		if v, err := db.Get(key); err != nil || string(v) != value(key) {
			lost++
		}
	}
	db.Close()
	json.NewEncoder(os.Stdout).Encode(map[string]any{
		"acked": len(acked), "lost": lost, "recovery_ms": float64(took.Microseconds()) / 1000,
	})
}
