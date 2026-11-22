export const metadata = { title: "HCplanner", description: "Hanover College major + Hanover Core planner" };
export default function RootLayout({ children }) {
  return (<html lang="en"><body style={{ fontFamily: "system-ui", maxWidth: 720, margin: "3rem auto", padding: "0 1rem" }}>{children}</body></html>);
}
