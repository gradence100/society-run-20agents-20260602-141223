"""Generate a self-contained HTML page with an interactive force-directed dependency graph."""

import json
from typing import List, Dict


def _graph_data_to_json(modules: List[Dict], edges: List[Dict]) -> str:
    """Convert graph data to D3.js-friendly JSON format."""
    nodes = []
    for m in modules:
        nodes.append({
            'id': m['id'],
            'label': m['label'],
            'file': m['file'],
            'group': 1,
        })

    # De-duplicate edges
    seen = set()
    unique_edges = []
    for e in edges:
        key = (e['source'], e['target'])
        if key not in seen:
            seen.add(key)
            unique_edges.append({'source': e['source'], 'target': e['target'], 'value': 1})

    data = {'nodes': nodes, 'links': unique_edges}
    return json.dumps(data, ensure_ascii=False, indent=2)


def generate_html(modules: List[Dict], edges: List[Dict], title: str = "repo-deps") -> str:
    """
    Generate a self-contained HTML page with D3.js force-directed graph.

    Args:
        modules: List of dicts with 'id', 'file', 'label'
        edges: List of dicts with 'source', 'target'
        title: Page title

    Returns:
        Complete HTML string
    """
    graph_json = _graph_data_to_json(modules, edges)

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f8f9fa; color: #333; }}
  header {{ background: #2c3e50; color: #fff; padding: 16px 24px; display: flex; align-items: center; justify-content: space-between; }}
  header h1 {{ font-size: 20px; font-weight: 600; }}
  header .stats {{ font-size: 14px; opacity: 0.8; }}
  #graph {{ width: 100vw; height: calc(100vh - 60px); }}
  .node-label {{ font-size: 11px; pointer-events: none; user-select: none; text-shadow: 0 1px 2px rgba(0,0,0,0.1); }}
  .tooltip {{ position: absolute; background: rgba(0,0,0,0.85); color: #fff; padding: 8px 12px; border-radius: 6px; font-size: 13px; pointer-events: none; display: none; max-width: 300px; line-height: 1.4; }}
  .legend {{ position: absolute; bottom: 20px; right: 20px; background: rgba(255,255,255,0.95); border: 1px solid #ddd; border-radius: 8px; padding: 12px 16px; font-size: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
  .legend-item {{ display: flex; align-items: center; gap: 8px; margin: 4px 0; }}
  .legend-dot {{ width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }}
  .legend-line {{ width: 20px; height: 2px; flex-shrink: 0; }}
</style>
</head>
<body>
<header>
  <h1>{title}</h1>
  <div class="stats">{len(modules)} modules, {len(edges)} dependencies</div>
</header>
<div id="graph"></div>
<div id="tooltip" class="tooltip"></div>
<div class="legend">
  <div class="legend-item"><div class="legend-dot" style="background:#3498db;"></div> Module</div>
  <div class="legend-item"><div class="legend-line" style="background:#95a5a6;"></div> Import edge</div>
</div>

<script src="https://d3js.org/d3.v7.min.js"></script>
<script>
var graphData = {graph_json};

var width = window.innerWidth;
var height = window.innerHeight - 60;

var svg = d3.select("#graph").append("svg")
    .attr("width", width)
    .attr("height", height);

var g = svg.append("g");

// Zoom
svg.call(d3.zoom().scaleExtent([0.1, 8]).on("zoom", (event) => {{
    g.attr("transform", event.transform);
}}));

var tooltip = d3.select("#tooltip");

var color = d3.scaleOrdinal(d3.schemeCategory10);

// Build simulation
var simulation = d3.forceSimulation(graphData.nodes)
    .force("link", d3.forceLink(graphData.links).id(d => d.id).distance(120))
    .force("charge", d3.forceManyBody().strength(-250))
    .force("center", d3.forceCenter(width / 2, height / 2))
    .force("collision", d3.forceCollide().radius(30));

// Draw edges (render links first so they appear behind nodes)
var link = g.append("g")
    .selectAll("line")
    .data(graphData.links)
    .join("line")
    .attr("stroke", "#95a5a6")
    .attr("stroke-width", 1.5)
    .attr("stroke-opacity", 0.6);

// Draw nodes
var node = g.append("g")
    .selectAll("circle")
    .data(graphData.nodes)
    .join("circle")
    .attr("r", 8)
    .attr("fill", d => color(d.group))
    .attr("stroke", "#fff")
    .attr("stroke-width", 1.5)
    .style("cursor", "pointer")
    .on("mouseover", function(event, d) {{
        tooltip.style("display", "block")
            .html(`<strong>${{d.label}}</strong><br>File: ${{d.file}}<br>Imports: ${{graphData.links.filter(l => l.source.id === d.id).length}} | Imported by: ${{graphData.links.filter(l => l.target.id === d.id).length}}`);
        d3.select(this).attr("r", 12);
    }})
    .on("mousemove", function(event) {{
        tooltip.style("left", (event.pageX + 12) + "px")
            .style("top", (event.pageY - 10) + "px");
    }})
    .on("mouseout", function() {{
        tooltip.style("display", "none");
        d3.select(this).attr("r", 8);
    }})
    .call(d3.drag()
        .on("start", (event, d) => {{
            if (!event.active) simulation.alphaTarget(0.3).restart();
            d.fx = d.x;
            d.fy = d.y;
        }})
        .on("drag", (event, d) => {{
            d.fx = event.x;
            d.fy = event.y;
        }})
        .on("end", (event, d) => {{
            if (!event.active) simulation.alphaTarget(0);
            d.fx = null;
            d.fy = null;
        }}));

// Draw labels
var label = g.append("g")
    .selectAll("text")
    .data(graphData.nodes)
    .join("text")
    .attr("class", "node-label")
    .text(d => d.label.length > 25 ? d.label.substring(0, 22) + "..." : d.label)
    .attr("dx", 12)
    .attr("dy", 4);

simulation.on("tick", () => {{
    link
        .attr("x1", d => d.source.x)
        .attr("y1", d => d.source.y)
        .attr("x2", d => d.target.x)
        .attr("y2", d => d.target.y);

    node
        .attr("cx", d => d.x)
        .attr("cy", d => d.y);

    label
        .attr("x", d => d.x)
        .attr("y", d => d.y);
}});

// Handle resize
window.addEventListener("resize", () => {{
    width = window.innerWidth;
    height = window.innerHeight - 60;
    svg.attr("width", width).attr("height", height);
    simulation.force("center", d3.forceCenter(width / 2, height / 2));
    simulation.alpha(0.3).restart();
}});
</script>
</body>
</html>'''
