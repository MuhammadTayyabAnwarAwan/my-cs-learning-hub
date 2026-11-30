# 03 · System Design

Study top to bottom. One topic per OOP/System-Design slot in the schedule (after OOP is finished).
For each topic: read the notes below, watch/read one resource, then do the exercise and add your own notes with [templates/system-design.md](../templates/system-design.md).

**Main resources (free):** [System Design Primer](https://github.com/donnemartin/system-design-primer) · [ByteByteGo YouTube](https://www.youtube.com/@ByteByteGo) · [ByteByteGo](https://bytebytego.com/) (some content is paid: optional).

## Fundamentals

### SD-01 · Client-server architecture

- **What it is:** Clients send requests; servers process them and send responses.
- **Why it is needed:** Separates the user interface from shared data and logic.
- **Key trade-off:** A single server is simple but is a single point of failure.
- **Interview question:** What changes when one server can no longer handle the load?
- **Exercise:** Draw the request flow of your Basketball Similarity FastAPI app.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-01.md`)_

### SD-02 · HTTP and HTTPS

- **What it is:** HTTP is the request/response protocol of the web; HTTPS is HTTP over TLS encryption.
- **Why it is needed:** Every API and website relies on it.
- **Key trade-off:** HTTPS adds a handshake cost but is required for security.
- **Interview question:** What happens during a TLS handshake?
- **Exercise:** Use your browser dev tools to list the HTTP methods, status codes and headers of one page load.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-02.md`)_

### SD-03 · REST APIs

- **What it is:** An API style built on resources (URLs), HTTP methods and stateless requests.
- **Why it is needed:** Gives clients a predictable, cacheable interface.
- **Key trade-off:** REST is simple but can over-fetch; GraphQL and gRPC solve different problems.
- **Interview question:** Design REST endpoints for a library system.
- **Exercise:** Write the OpenAPI spec for your LLM-006 RAG API.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-03.md`)_

### SD-04 · DNS

- **What it is:** The internet's phone book: it turns names into IP addresses.
- **Why it is needed:** Humans use names; machines route by IP.
- **Key trade-off:** Long TTLs reduce lookups but slow down changes.
- **Interview question:** Walk through a DNS lookup step by step.
- **Exercise:** Run nslookup/dig for three domains and explain each record type you see.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-04.md`)_

### SD-05 · TCP/IP

- **What it is:** The protocol stack that moves packets reliably (TCP) or quickly (UDP) across networks.
- **Why it is needed:** All distributed systems sit on top of it.
- **Key trade-off:** TCP gives reliability at the cost of latency; UDP is faster but unreliable.
- **Interview question:** Why does video calling often use UDP?
- **Exercise:** Capture a TCP handshake in Wireshark (links to Computer Networks).
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-05.md`)_

### SD-06 · Latency and throughput

- **What it is:** Latency is time per request; throughput is requests per second.
- **Why it is needed:** They define how fast a system feels and how much it can serve.
- **Key trade-off:** Batching raises throughput but can increase latency.
- **Interview question:** Name the latency numbers every engineer should know.
- **Exercise:** Measure latency and throughput of one of your APIs with a simple load script.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-06.md`)_

### SD-07 · Availability and reliability

- **What it is:** Availability is the % of time a system works; reliability is how rarely it fails.
- **Why it is needed:** Users and businesses depend on systems staying up.
- **Key trade-off:** More nines cost much more money and complexity.
- **Interview question:** What does 99.9% availability mean in downtime per year?
- **Exercise:** List the single points of failure in one of your projects.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-07.md`)_

## Core Concepts

### SD-08 · Load balancing

- **What it is:** Spreading requests across several servers.
- **Why it is needed:** Removes single points of failure and adds capacity.
- **Key trade-off:** Round-robin is simple; least-connections adapts to load; sticky sessions complicate scaling.
- **Interview question:** L4 vs L7 load balancers?
- **Exercise:** Run two copies of a FastAPI app behind nginx locally.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-08.md`)_

### SD-09 · Caching

- **What it is:** Keeping frequently used data in fast storage (memory) close to where it is used.
- **Why it is needed:** Cuts latency and database load.
- **Key trade-off:** Caches can serve stale data; invalidation is hard.
- **Interview question:** Cache-aside vs write-through vs write-back?
- **Exercise:** Add an in-memory cache to your RAG app and measure the speed-up.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-09.md`)_

### SD-10 · CDNs

- **What it is:** A network of servers near users that cache static content.
- **Why it is needed:** Reduces latency for users far from your origin server.
- **Key trade-off:** Great for static files; dynamic content is harder to cache.
- **Interview question:** How does a CDN decide what to cache?
- **Exercise:** Check response headers of a site to see which CDN serves it.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-10.md`)_

### SD-11 · Database indexing

- **What it is:** Extra data structures (B+ trees, hashes) that make lookups fast.
- **Why it is needed:** Without indexes, queries scan whole tables.
- **Key trade-off:** Indexes speed reads but slow writes and use storage.
- **Interview question:** When can an index make a query slower?
- **Exercise:** Use EXPLAIN on a SQL 50 query before and after adding an index.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-11.md`)_

### SD-12 · SQL vs NoSQL

- **What it is:** Relational databases with schemas and joins vs flexible document/key-value/graph stores.
- **Why it is needed:** Choosing the wrong store causes pain at scale.
- **Key trade-off:** SQL gives consistency and joins; NoSQL gives flexible schemas and easier horizontal scaling.
- **Interview question:** Which database would you choose for a chat app and why?
- **Exercise:** Model the same data in MySQL and MongoDB and compare queries.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-12.md`)_

### SD-13 · Replication

- **What it is:** Keeping copies of data on several machines.
- **Why it is needed:** Survives failures and spreads read load.
- **Key trade-off:** Synchronous replication is safe but slow; asynchronous is fast but can lose data.
- **Interview question:** Leader-follower vs multi-leader replication?
- **Exercise:** Draw what happens when the leader fails.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-13.md`)_

### SD-14 · Sharding

- **What it is:** Splitting data across machines by a key.
- **Why it is needed:** One machine cannot hold or serve everything.
- **Key trade-off:** Sharding adds capacity but makes cross-shard queries and rebalancing hard.
- **Interview question:** How do you choose a shard key?
- **Exercise:** Shard a users table by user_id and list the queries that become hard.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-14.md`)_

### SD-15 · Message queues

- **What it is:** Buffers that let services send work asynchronously (Kafka, RabbitMQ).
- **Why it is needed:** Decouples services and absorbs traffic spikes.
- **Key trade-off:** Adds delivery semantics problems: at-least-once vs exactly-once.
- **Interview question:** How do you make consumers idempotent?
- **Exercise:** Add a background job queue to process uploads in one of your apps.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-15.md`)_

### SD-16 · Rate limiting

- **What it is:** Limiting how many requests a client can make in a time window.
- **Why it is needed:** Protects services from abuse and overload.
- **Key trade-off:** Token bucket allows bursts; fixed windows are simple but bursty at edges.
- **Interview question:** Design a rate limiter for an API.
- **Exercise:** Implement a token-bucket limiter in Python with tests.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-16.md`)_

### SD-17 · Consistent hashing

- **What it is:** A hashing scheme where adding/removing servers moves only a few keys.
- **Why it is needed:** Makes caches and shards resizable.
- **Key trade-off:** Needs virtual nodes to balance load.
- **Interview question:** Why not just use hash(key) % N?
- **Exercise:** Simulate key movement with % N vs consistent hashing in Python.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-17.md`)_

### SD-18 · Distributed systems basics

- **What it is:** Many machines working as one system over an unreliable network.
- **Why it is needed:** Needed for scale and fault tolerance.
- **Key trade-off:** Partial failures and clock issues make reasoning hard.
- **Interview question:** What are the fallacies of distributed computing?
- **Exercise:** Read the Distributed Systems core subject notes and summarise failure models.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-18.md`)_

### SD-19 · CAP theorem

- **What it is:** During a network partition you must choose consistency or availability.
- **Why it is needed:** Guides database choices.
- **Key trade-off:** CP systems may reject requests; AP systems may return stale data.
- **Interview question:** Give a CP and an AP example.
- **Exercise:** Classify five databases you know as CP or AP.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-19.md`)_

### SD-20 · Event-driven architecture

- **What it is:** Services react to events published on a bus instead of calling each other directly.
- **Why it is needed:** Loose coupling and easy extension.
- **Key trade-off:** Harder to trace and debug; eventual consistency.
- **Interview question:** Events vs commands?
- **Exercise:** Redesign a notification feature as event-driven.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-20.md`)_

## Design Problems

### SD-21 · URL Shortener

- **What it is:** Turn long URLs into short codes and redirect.
- **Why it is needed:** Classic first design question: covers hashing, storage, caching.
- **Key trade-off:** Random IDs vs counters vs hashes; read-heavy caching.
- **Interview question:** How do you avoid collisions and handle 10k redirects/second?
- **Exercise:** Build a minimal FastAPI URL shortener.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-21.md`)_

### SD-22 · Chat Application

- **What it is:** Real-time 1:1 and group messaging.
- **Why it is needed:** Covers WebSockets, presence, message storage and ordering.
- **Key trade-off:** Push (WebSockets) vs polling; message ordering across devices.
- **Interview question:** How do you deliver messages to offline users?
- **Exercise:** Draw the architecture and data model.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-22.md`)_

### SD-23 · Notification System

- **What it is:** Send push, email and SMS reliably at scale.
- **Why it is needed:** Every product needs it.
- **Key trade-off:** Retries vs duplicates; user preferences; rate limits.
- **Interview question:** How do you avoid sending the same notification twice?
- **Exercise:** Design the queue and retry logic.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-23.md`)_

### SD-24 · File Storage System

- **What it is:** Upload, store and sync files (like Google Drive).
- **Why it is needed:** Covers chunking, object storage and metadata.
- **Key trade-off:** Chunked uploads and deduplication vs simplicity.
- **Interview question:** How do you sync changes between devices?
- **Exercise:** Design the metadata schema and upload flow.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-24.md`)_

### SD-25 · Video Streaming Platform

- **What it is:** Upload, transcode and stream video (like YouTube).
- **Why it is needed:** Combines storage, CDNs and processing pipelines.
- **Key trade-off:** Pre-transcoding many resolutions costs storage but improves playback.
- **Interview question:** How does adaptive bitrate streaming work?
- **Exercise:** Draw the upload → transcode → CDN pipeline.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-25.md`)_

### SD-26 · Social Media Feed

- **What it is:** Show each user a ranked feed of posts from people they follow.
- **Why it is needed:** Classic fan-out problem.
- **Key trade-off:** Fan-out on write vs fan-out on read (celebrities).
- **Interview question:** How do you handle a user with 50 million followers?
- **Exercise:** Compare both fan-out approaches with numbers.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-26.md`)_

### SD-27 · E-commerce Platform

- **What it is:** Catalogue, cart, orders, payments, inventory.
- **Why it is needed:** Covers transactions and consistency where money is involved.
- **Key trade-off:** Strong consistency for payments vs availability for browsing.
- **Interview question:** How do you avoid overselling the last item?
- **Exercise:** Design the order and inventory services.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-27.md`)_

### SD-28 · Ride-sharing System

- **What it is:** Match riders to nearby drivers in real time.
- **Why it is needed:** Covers geospatial indexing and real-time updates.
- **Key trade-off:** Location update frequency vs cost; matching fairness.
- **Interview question:** How do you find the nearest drivers quickly?
- **Exercise:** Explain geohashing or quadtrees with a drawing.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-28.md`)_

### SD-29 · Search Engine

- **What it is:** Crawl, index and rank documents for queries.
- **Why it is needed:** Combines crawling, inverted indexes and ranking (links to your NLP/RAG work).
- **Key trade-off:** Index freshness vs cost; keyword vs semantic search.
- **Interview question:** How does an inverted index work?
- **Exercise:** Build a tiny inverted index over your notes and compare with NLP-007 semantic search.
- **How it works / diagram / real examples / common mistakes:** _add in your own notes (`notes/SD-29.md`)_
