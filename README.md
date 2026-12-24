<p align="center">
  <a href="https://arya-mehta.vercel.app/"><img src="assets/header.svg" alt="Arya Mehta. Backend, data platforms and applied AI. Python, Go, Java, TypeScript." width="100%"></a>
</p>

## About

I'm Arya, a software engineer in the San Francisco Bay Area. I build backend systems, data platforms and applied AI, and I like the projects where you can measure whether the thing works.

Lately that has meant a storage engine and an API gateway in Go, an agent that picks compiler passes and gets timed against `clang -O3`, and a team project that runs six AI models on one machine so patients' rehab videos stay off the cloud. Before that I was a backend engineer at MeteoControl, and I built pipelines for 1M+ records a day at Dupat Infotronicx.

I'm at San José State for an M.S. in Applied Data Science, and I'm looking for backend, data platform and applied AI roles.

**[Portfolio](https://arya-mehta.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arya-mehta-/) · [Medium](https://medium.com/@aryaMehta26) · [Email](mailto:aryamehta456@gmail.com)**

<img src="assets/path.svg" alt="2022: data pipelines at Dupat Infotronicx. 2024: backend engineer at MeteoControl. 2025: M.S. in Applied Data Science at San Jose State. 2026: StrataDB and CloudGate in Go. Next: a backend, data or applied AI role." width="100%">

<p align="center">
<a href="https://arya-mehta.vercel.app/"><img src="assets/danger.svg" alt="Don't click here. It opens my portfolio." width="230"></a>
</p>

## Featured projects

<table><tr><td>

<a href="https://github.com/aryaMehta26/StrataDB"><img src="assets/stratadb.svg" alt="StrataDB. Writes go to the log and to memory. The process is killed, memory is lost, and the log replays every write. 1,000 forced kills in CI, 0 acknowledged writes lost, 31.8x durable write throughput with 80 writers." width="100%"></a>

[StrataDB](https://github.com/aryaMehta26/StrataDB) is a key-value storage engine I wrote from scratch in Go. A CI job kills it with SIGKILL and restarts it 1,000 times, and it hasn't lost an acknowledged write ([transcript](https://github.com/aryaMehta26/StrataDB/blob/HEAD/benchmarks/crash-recovery.txt)). Letting concurrent writers share one fsync raised durable write throughput 31.8x with 80 writers ([benchmark](https://github.com/aryaMehta26/StrataDB/blob/HEAD/benchmarks/group-commit.txt)). Cold tables can live in S3 and are read by byte range.

</td></tr></table>

<br>

<table><tr><td>

<a href="https://github.com/aryaMehta26/CloudGate-Distributed-API-GATEWAY"><img src="assets/cloudgate.svg" alt="CloudGate. Requests from three tenants reach a gate. The flooding tenant gets 429s while the others reach their upstreams. 11,240 requests a second at 47.1 ms p99 on one replica." width="100%"></a>

[CloudGate](https://github.com/aryaMehta26/CloudGate-Distributed-API-GATEWAY) is a multi-tenant API gateway in Go. It stops one noisy tenant or one failing service from taking everyone else down, using Redis rate limits, circuit breakers and a concurrency cap per tenant. One replica on an M2 Pro handled 11,240 requests a second at 47.1 ms p99.

</td></tr></table>

<br>

<table><tr><td>

<a href="https://github.com/aryaMehta26/passpilot"><img src="assets/passpilot.svg" alt="PassPilot. An agent stacks five LLVM passes, then races clang -O3 on quicksort: 0.229 s against 0.240 s. Its best results beat -O3 by 1.23x on crc32, 1.12x on sieve and 1.04x on quicksort." width="100%"></a>

[PassPilot](https://github.com/aryaMehta26/passpilot) is an AI agent that chooses LLVM optimization passes by reading the compiler's own feedback. The three speedups above are its best results out of 12 C programs. The repo compares it with random search, a genetic algorithm and a learned cost model on the same budget, including the programs where it loses to `-O3`.

</td></tr></table>

<br>

<table><tr><td>

<a href="https://github.com/aryaMehta26/recovery-monitor"><img src="assets/recovery.svg" alt="Recovery Monitor. A figure squats inside a glass box while a chart tracks the knee angle and reps are counted. 99.2% of exercises recognized, 5.3 degrees average knee-angle error, 6 AI models running on the device." width="100%"></a>

[Recovery Monitor](https://github.com/aryaMehta26/recovery-monitor) checks home rehab exercises from video and gives the physiotherapist measurements to review. Everything runs on one HP ZGX Nano, so the video never goes to a cloud AI service. Fine-tuning a vision model on the device took exercise recognition from 63.4% to 99.2% on people it had never seen, and side-view knee angles land within 5.3° of motion capture on average. It's a team project: I built the squat model, the backend and the patient and physio portals.

</td></tr></table>

<br>

<table><tr><td>

<a href="https://github.com/aryaMehta26/gridsite"><img src="assets/gridsite.svg" alt="GridSite. A 3D map of the Bay Area and Stockton. Each column is the best truck-charging site in that square, taller and brighter when it scores higher." width="100%"></a>

[GridSite](https://github.com/aryaMehta26/gridsite) finds places to charge electric trucks. A Python pipeline scores nearly 1,400 industrial sites by distance to high-voltage substations and freeways, and refreshes every week. Each column above is the best real site in its square. [Open the live map](https://aryamehta26.github.io/gridsite/).

</td></tr></table>

<br>

<table><tr><td>

<a href="https://github.com/aryaMehta26/Graph-Based-Fraud-Intelligence-Platform"><img src="assets/fraud.svg" alt="Fraud Intelligence. A laundering ring of six accounts lifts out of a transaction graph. 31.9M synthetic transactions. Graph features raise PR-AUC from 0.30 to 0.46." width="100%"></a>

[Fraud Intelligence](https://github.com/aryaMehta26/Graph-Based-Fraud-Intelligence-Platform) is a team capstone that models 31.9M synthetic bank transactions as a Neo4j graph. Laundering rings are easier to spot by who is connected to whom, and adding graph features to XGBoost raised PR-AUC from 0.30 to 0.46.

</td></tr></table>

## Tech stack

<img src="assets/stack.svg" alt="Languages: Python, Go, Java, TypeScript, JavaScript, C++, Bash. Backend and web: FastAPI, Spring Boot, React, Next.js, Tailwind, Three.js, Vite. Data: Spark, Airflow, PostgreSQL, Redis, MongoDB, Cassandra, Neo4j. AI and ML: PyTorch, LangGraph, LangChain, scikit-learn, Hugging Face, MLflow, Ollama. Infrastructure: Kubernetes, Docker, Helm, GitHub Actions, Prometheus, Grafana, AWS." width="100%">

Also in my projects: gRPC, dbt, Great Expectations, OpenLineage, LLVM, XGBoost, LightGBM, OpenCV, MediaPipe, Streamlit, GSAP, pytest.

## All other projects

<p align="center">
<a href="https://github.com/aryaMehta26/LayoverOS"><img src="assets/card-layover.svg" alt="LayoverOS. Agents that help stranded travelers, with memory that survives a restart. Team hackathon project. Built with LangGraph, MongoDB." width="415"></a>
<a href="https://github.com/aryaMehta26/pacific-gateway"><img src="assets/card-pacific.svg" alt="Pacific Security Gateway. Screens questions before they reach a company LLM, even harmless ones that add up to a leak. Built with Python, Ollama." width="415"></a>
<a href="https://github.com/aryaMehta26/data-platform"><img src="assets/card-dataplatform.svg" alt="Data Platform. Batch ETL on Kubernetes with data-quality rules, metrics and runbooks. Built with Airflow, Spark." width="415"></a>
<a href="https://github.com/aryaMehta26/Automated-Data-Governance-Metadata-Catalog"><img src="assets/card-catalog.svg" alt="Metadata Catalog. Collects dataset metadata, lineage and quality checks automatically. Built with dbt, Great Expectations." width="415"></a>
<a href="https://github.com/aryaMehta26/multi-step-AI-pipelines"><img src="assets/card-release.svg" alt="AI Release Pipelines. A 12-step agent pipeline that scores whether a release is ready to ship. Built with Next.js, TypeScript." width="415"></a>
<a href="https://github.com/aryaMehta26/enterprise-rag"><img src="assets/card-rag.svg" alt="Enterprise RAG. Finds the right page in your documents, then answers from it. Built with FastAPI, pgvector, React." width="415"></a>
<a href="https://github.com/aryaMehta26/TwinMind"><img src="assets/card-twinmind.svg" alt="TwinMind. Listens to a meeting and keeps three suggestions on screen. Built with JavaScript, Whisper." width="415"></a>
<a href="https://github.com/aryaMehta26/AI-Email-Drafting-Agent"><img src="assets/card-email.svg" alt="Email Drafting Agent. Drafts replies for you to edit and send. Built with React, TypeScript." width="415"></a>
<a href="https://github.com/aryaMehta26/TrustGuard-AI"><img src="assets/card-trustguard.svg" alt="TrustGuard AI. Finds fake reviews and ranks products by the trusted ones. Built with PySpark, MLlib." width="415"></a>
<a href="https://github.com/aryaMehta26/WattWise-FL-Federated-Privacy-Preserving-Energy-Forecasts-for-Smart-Buildings"><img src="assets/card-wattwise.svg" alt="WattWise-FL. Forecasts building energy use without pooling the raw data. Built with a teammate. Built with Python, LightGBM." width="415"></a>
<a href="https://github.com/aryaMehta26/Netflix_popularity_Predicition"><img src="assets/card-netflix.svg" alt="Netflix Popularity. Predicts whether a show will be popular before it airs. Built with scikit-learn." width="415"></a>
<a href="https://github.com/aryaMehta26/sj-hopes"><img src="assets/card-sjhopes.svg" alt="SJ Hopes. Shelter map and case management for San Jose. Team hackathon project. Built with Spring Boot, Next.js." width="415"></a>
<a href="https://github.com/aryaMehta26/Hyrzilla"><img src="assets/card-hyrzilla.svg" alt="Hyrzilla. Website for a recruiting and job-search service. Built with React, Vite." width="415"></a>
<a href="https://github.com/aryaMehta26/portfolio"><img src="assets/card-portfolio.svg" alt="Portfolio. The source of arya-mehta.vercel.app. Built with Next.js, TypeScript." width="415"></a>
</p>

Three of these are live: [TwinMind](https://twinmindarya.netlify.app), [Hyrzilla](https://hyrzilla.vercel.app) and [my portfolio](https://arya-mehta.vercel.app/).

## Try it

<a href="https://github.com/aryaMehta26/aryaMehta26/issues/new?title=Kill%20the%20database&body=Press%20the%20green%20button%20to%20submit%20this%20issue.%20A%20GitHub%20Action%20will%20start%20StrataDB%2C%20kill%20it%20in%20the%20middle%20of%20its%20writes%2C%20recover%20it%2C%20and%20reply%20here%20with%20what%20survived."><img src="assets/crash.svg" alt="Kill my database. Click to open an issue that kills a running StrataDB and reports how many writes survived." width="100%"></a>

<a href="https://github.com/aryaMehta26/aryaMehta26/issues/new?title=Feed%20the%20cat&body=Press%20the%20green%20button%20to%20submit%20this%20issue.%20The%20cat%20gets%20a%20meal%20and%20your%20username%20goes%20next%20to%20her%20bowl."><img src="assets/bowl.svg" alt="Feed the cat. Click to open an issue that feeds her and puts your username next to the bowl." width="100%"></a>

Each card opens a prefilled GitHub issue. Submit it, and about a minute later you get a reply and the card updates.

## GitHub activity

<img src="assets/city.svg" alt="My contributions in the past year drawn as a city under the current San Jose sky. Each building is a week, each lit window is one contribution, and the cat on the rooftops sleeps, walks or runs depending on my last seven days." width="100%">

<img src="assets/shelf.svg" alt="A trophy shelf with my yearly contributions, public repos, busiest day, longest streak and 1,000 crash tests passed." width="100%">

<img src="assets/yarn.svg" alt="Balls of yarn sized by how much code I have in each language: Python is the largest, then TypeScript, JavaScript and Go." width="100%">

## Writing

<a href="https://medium.com/@aryaMehta26/i-applied-to-google-swe-intern-for-summer-2026-usa-heres-everything-that-happened-dbd0abe41b18"><img src="assets/post-google.svg" alt="Article: I applied to Google SWE Intern for Summer 2026. Here is everything that happened." width="100%"></a>

<p align="center">
<a href="https://medium.com/@aryaMehta26/%EF%B8%8F-how-google-manages-and-deploys-terabytes-of-code-with-thousands-of-engineers-c9a30f427505"><img src="assets/post-monorepo.svg" alt="Article: How Google manages and deploys terabytes of code with thousands of engineers." width="415"></a>
<a href="https://medium.com/@aryaMehta26/most-developers-miss-this-simple-frontend-security-trick-secure-headers-29a9cf231094"><img src="assets/post-headers.svg" alt="Article: Most developers miss this simple frontend security trick: secure headers." width="415"></a>
<a href="https://medium.com/@aryaMehta26/decoding-the-next-big-hit-how-we-built-a-crystal-ball-for-netflix-content-before-it-airs-7ba73ec5f2b6"><img src="assets/post-netflix.svg" alt="Article: How I built a crystal ball for Netflix content before it airs." width="415"></a>
<a href="https://medium.com/@aryaMehta26/winning-sj-hacks-2025-building-sj-hope-navigator-a-platform-to-connect-shelter-support-and-f3a2c6cad61c"><img src="assets/post-sjhopes.svg" alt="Article: Building SJ Hopes at SJ Hacks 2025." width="415"></a>
</p>

[More on Medium](https://medium.com/@aryaMehta26)
