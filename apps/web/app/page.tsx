import { useState } from "react";
import { Candidate, Report } from "@devintel/shared/types";

export default function Home() {
  const [github, setGithub] = useState("");
  const [report, setReport] = useState<Report | null>(null);

  async function handleAnalyze() {
    const res = await fetch("http://localhost:8000/score", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id: github, githubUrl: github }),
    });
    setReport(await res.json());
  }

  return (
    <main className="p-8 space-y-4">
      <input className="border p-2" placeholder="GitHub URL" value={github}
             onChange={e => setGithub(e.target.value)} />
      <button className="bg-blue-500 text-white px-4 py-2" onClick={handleAnalyze}>
        Analyze
      </button>

      {report && (
        <section>
          <h2 className="text-xl font-bold">Delivery: {report.scores.delivery.score}</h2>
        </section>
      )}
    </main>
  );
}
