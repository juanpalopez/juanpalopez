<p align="center">
  <a href="https://juanpalopez.github.io">
    <img src="./assets/hero.svg" width="100%" alt="Juan Pablo Lopez — Senior Software Engineer at Trade Republic, London. Distributed systems, Kotlin, Kafka, Kubernetes.">
  </a>
</p>

<p align="center">
  <a href="https://juanpalopez.github.io"><b>website</b></a> &nbsp;·&nbsp;
  <a href="https://juanpalopez.github.io/writing"><b>devlog</b></a> &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/juanlopezguzman"><b>linkedin</b></a> &nbsp;·&nbsp;
  <a href="https://www.youtube.com/@juanpalop_tech"><b>youtube</b></a>
</p>

<p align="center">
  <a href="https://github.com/juanpalopez"><img src="./assets/stats.svg" width="100%" alt="My GitHub contributions over the last year: a green activity grid, with the split between commits, pull requests, code review and issues"></a>
</p>

I'm a software engineer who builds distributed systems: event-driven services in Kotlin, Kafka and Kubernetes. Currently at **Trade Republic**, previously at **Meta** and **Braze**.

Off the clock I tinker: a terminal UI for watching AI agents, a tower-defense game, a blockchain from scratch. Building things is how I find out how they work.

## `projects/`

### [neonhive](https://github.com/juanpalopez/neonhive)

What are my agents actually doing? A terminal UI that turns Claude Code and Codex CLI sessions into a live, animated graph of agents and subagents. Replay any session, estimate its cost, and spot agents that are stuck or looping. It only reads transcripts: no network code, no writes.

<a href="https://github.com/juanpalopez/neonhive"><img src="https://raw.githubusercontent.com/juanpalopez/neonhive/main/docs/demo.gif" width="100%" alt="neonhive demo: a main agent spawns subagents, shown as a live graph with an event stream, tokens and cost"></a>

```sh
cargo install neonhive
neonhive --demo
```

`Rust` `ratatui` `TUI` `AI agents`

### Written in [Blood](https://blood-lang.org)

<p align="center">
  <a href="https://github.com/juanpalopez/bloodman"><img src="./assets/card-bloodman.png" width="256" alt="bloodman: containers, and isolated sandboxes for AI agents. For Linux and macOS. Blood."></a>
  <a href="https://github.com/juanpalopez/plasmux"><img src="./assets/card-plasmux.png" width="256" alt="plasmux: a terminal multiplexer with sessions that stay alive and a sidebar that tracks your AI agents. Blood."></a>
  <a href="https://github.com/juanpalopez/cardio"><img src="./assets/card-cardio.png" width="256" alt="cardio: an async runtime, what Tokio does for Rust. 100,000 sleeping tasks on one thread. Blood."></a>
</p>

### More

<p align="center">
  <a href="https://github.com/juanpalopez/psychic-bassoon"><img src="./assets/card-kingdom.png" width="392" alt="Kingdom of the Fold: tower defense in a folded-paper kingdom. In alpha, with builds for Linux, Windows and macOS. Godot 4, Blender."></a>
  <a href="https://github.com/juanpalopez/stratum"><img src="./assets/card-stratum.png" width="392" alt="Stratum: a layer-1 blockchain from scratch in Rust. Done: hashes, keys, transactions, Merkle trees. Next: state, networking, consensus, VM."></a>
</p>

## `how-i-work/`

- **Write it down first.** RFCs and trade-offs before code, so the decision outlives the meeting.
- **Make failure boring.** Idempotent consumers, safe migrations, rollbacks that have been rehearsed.
- **Observe, don't guess.** If on-call can't answer the question from a dashboard, the feature isn't done.

<p align="center"><sub>MSc Computer Science, University of London &nbsp;·&nbsp; London, via Peru 🇵🇪</sub></p>
