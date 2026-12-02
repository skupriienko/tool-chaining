#![forbid(unsafe_code)]

use std::collections::{HashMap, VecDeque};

pub fn has_cycle_iterative(nodes: &[String], edges: &[(String, String)]) -> bool {
    let mut id_to_idx: HashMap<&str, usize> = HashMap::with_capacity(nodes.len());
    for (idx, n) in nodes.iter().enumerate() {
        id_to_idx.insert(n.as_str(), idx);
    }

    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); nodes.len()];
    for (src, dst) in edges {
        if let (Some(&u), Some(&v)) = (id_to_idx.get(src.as_str()), id_to_idx.get(dst.as_str())) {
            adj[u].push(v);
        }
    }

    // 0 = unvisited, 1 = visiting, 2 = visited
    let mut color = vec![0u8; nodes.len()];
    let mut stack: Vec<(usize, usize)> = Vec::new();

    for start in 0..nodes.len() {
        if color[start] != 0 {
            continue;
        }
        color[start] = 1;
        stack.push((start, 0));

        while let Some((u, edge_idx)) = stack.pop() {
            if edge_idx < adj[u].len() {
                stack.push((u, edge_idx + 1));
                let v = adj[u][edge_idx];
                if color[v] == 1 {
                    return true;
                }
                if color[v] == 0 {
                    color[v] = 1;
                    stack.push((v, 0));
                }
            } else {
                color[u] = 2;
            }
        }
    }
    false
}

pub fn kahn_toposort(nodes: &[String], edges: &[(String, String)]) -> Option<Vec<String>> {
    let mut id_to_idx: HashMap<&str, usize> = HashMap::with_capacity(nodes.len());
    for (idx, n) in nodes.iter().enumerate() {
        id_to_idx.insert(n.as_str(), idx);
    }

    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); nodes.len()];
    let mut indeg = vec![0usize; nodes.len()];
    for (src, dst) in edges {
        if let (Some(&u), Some(&v)) = (id_to_idx.get(src.as_str()), id_to_idx.get(dst.as_str())) {
            adj[u].push(v);
            indeg[v] += 1;
        }
    }

    let mut q: VecDeque<usize> = VecDeque::new();
    for (idx, &d) in indeg.iter().enumerate() {
        if d == 0 {
            q.push_back(idx);
        }
    }

    let mut order = Vec::with_capacity(nodes.len());
    while let Some(u) = q.pop_front() {
        order.push(nodes[u].clone());
        for &v in &adj[u] {
            indeg[v] -= 1;
            if indeg[v] == 0 {
                q.push_back(v);
            }
        }
    }
    if order.len() == nodes.len() {
        Some(order)
    } else {
        None
    }
}

pub fn sanitize_mermaid_label(raw: &str) -> String {
    let mut out = String::with_capacity(raw.len() + 16);
    for ch in raw.chars() {
        match ch {
            '&' => out.push_str("&amp;"),
            '<' => out.push_str("&lt;"),
            '>' => out.push_str("&gt;"),
            '"' => out.push_str("&quot;"),
            '\'' => out.push_str("&#x27;"),
            '[' => out.push_str("&#91;"),
            ']' => out.push_str("&#93;"),
            _ => out.push(ch),
        }
    }
    out
}

pub fn sort_branches_desc<'a>(branches: &mut [(&'a str, &'a str, f64, &'a str)]) {
    branches.sort_by(|a, b| b.2.total_cmp(&a.2));
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn iterative_dfs_handles_deep_graph_without_overflow() {
        let nodes: Vec<String> = (0..2000).map(|i| format!("n_{i}")).collect();
        let mut edges: Vec<(String, String)> = (0..1999)
            .map(|i| (format!("n_{i}"), format!("n_{}", i + 1)))
            .collect();
        assert!(!has_cycle_iterative(&nodes, &edges));
        edges.push(("n_1999".to_string(), "n_0".to_string()));
        assert!(has_cycle_iterative(&nodes, &edges));
    }

    #[test]
    fn kahn_toposort_orders_dag_and_rejects_cycle() {
        let nodes = vec!["a".into(), "b".into(), "c".into()];
        let edges = vec![("a".into(), "b".into()), ("b".into(), "c".into())];
        assert_eq!(kahn_toposort(&nodes, &edges), Some(nodes.clone()));
        let cyclic = vec![("a".into(), "b".into()), ("b".into(), "a".into())];
        assert_eq!(kahn_toposort(&nodes, &cyclic), None);
    }

    #[test]
    fn mermaid_sanitizer_escapes_html_and_brackets() {
        let s = sanitize_mermaid_label("<script>[xss]</script>");
        assert!(!s.contains('<'));
        assert!(!s.contains('['));
        assert!(s.contains("&lt;script&gt;"));
        assert!(s.contains("&#91;xss&#93;"));
    }

    #[test]
    fn branch_sorter_orders_descending_by_affinity() {
        let mut b = vec![("low", "SIM", 0.2, ""), ("high", "CRI", 0.9, ""), ("mid", "SIM", 0.5, "")];
        sort_branches_desc(&mut b);
        assert_eq!(b[0].0, "high");
        assert_eq!(b[1].0, "mid");
        assert_eq!(b[2].0, "low");
    }
}
