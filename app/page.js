export default function Home() {
  return (<main>
    <h1>HCplanner</h1>
    <p>Maps one Hanover College major plus the Hanover Core and counts the free courses left over. The math is a fixed optimizer, not an AI guess.</p>
    <p>Tools for ChatGPT: <code>/api/mcp</code>. Data: <a href="/api/majors">/api/majors</a>.</p>
    <p>Figures use the 2026-27 catalogue. Anything marked as not modelled makes the free-course number an overestimate. Confirm every plan with an advisor and the Registrar.</p>
  </main>);
}
