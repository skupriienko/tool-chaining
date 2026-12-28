#![forbid(unsafe_code)]

use std::env;
use std::io::{self, Read, Write};

use tool_chaining_rs::{has_cycle_iterative, sanitize_mermaid_label};

fn json_escape(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 8);
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out
}

fn handle_request(payload: &str) -> String {
    if let Some(rest) = payload.strip_prefix("HAS_CYCLE\n") {
        let mut lines = rest.lines();
        let node_count: usize = lines.next().and_then(|s| s.parse().ok()).unwrap_or(0);
        let mut nodes = Vec::with_capacity(node_count);
        for _ in 0..node_count {
            if let Some(n) = lines.next() {
                nodes.push(n.to_string());
            }
        }
        let mut edges = Vec::new();
        for line in lines {
            if let Some((src, dst)) = line.split_once('\t') {
                edges.push((src.to_string(), dst.to_string()));
            }
        }
        let cycle = has_cycle_iterative(&nodes, &edges);
        return format!(
            "{{\"ok\":true,\"has_cycle\":{}}}",
            if cycle { "true" } else { "false" }
        );
    }
    if let Some(raw) = payload.strip_prefix("SANITIZE_MERMAID\n") {
        let cleaned = sanitize_mermaid_label(raw);
        return format!("{{\"ok\":true,\"label\":\"{}\"}}", json_escape(&cleaned));
    }
    "{\"ok\":false,\"error\":\"Invalid command\"}".to_string()
}

fn run_worker() -> io::Result<()> {
    let stdin = io::stdin();
    let stdout = io::stdout();
    let mut reader = io::BufReader::new(stdin.lock());
    let mut writer = io::BufWriter::new(stdout.lock());

    loop {
        let mut len_buf = [0u8; 4];
        match reader.read_exact(&mut len_buf) {
            Ok(()) => {}
            Err(e) if e.kind() == io::ErrorKind::UnexpectedEof => break,
            Err(e) => return Err(e),
        }
        let len = u32::from_be_bytes(len_buf) as usize;
        let mut buf = vec![0u8; len];
        reader.read_exact(&mut buf)?;
        let payload = String::from_utf8_lossy(&buf);
        let resp = handle_request(&payload);
        let resp_bytes = resp.as_bytes();
        writer.write_all(&(resp_bytes.len() as u32).to_be_bytes())?;
        writer.write_all(resp_bytes)?;
        writer.flush()?;
    }
    Ok(())
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.iter().any(|a| a == "--version") {
        println!("tool-chaining-rs {}", env!("CARGO_PKG_VERSION"));
        return;
    }
    if args.iter().any(|a| a == "--worker") {
        if let Err(e) = run_worker() {
            eprintln!("worker error: {e}");
            std::process::exit(1);
        }
        return;
    }
    eprintln!("Usage: tool-chaining-rs [--version | --worker]");
    std::process::exit(2);
}
