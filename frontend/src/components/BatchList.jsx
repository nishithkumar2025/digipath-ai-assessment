import { useEffect, useState } from "react";

const API_URL = "http://127.0.0.1:8000/batches";

function BatchList() {
  const [batches, setBatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [statusFilter, setStatusFilter] = useState("");

  async function fetchBatches() {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(API_URL);

      if (!response.ok) {
        throw new Error("Failed to fetch batches.");
      }

      const data = await response.json();
      setBatches(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchBatches();
  }, []);

  const filteredBatches = statusFilter
    ? batches.filter((batch) => batch.status === statusFilter)
    : batches;

  const total = batches.length;
  const queued = batches.filter((b) => b.status === "queued").length;
  const processing = batches.filter(
    (b) => b.status === "processing"
  ).length;
  const completed = batches.filter(
    (b) => b.status === "completed"
  ).length;
  const failed = batches.filter((b) => b.status === "failed").length;

  if (loading) {
    return <h2>Loading batches...</h2>;
  }

  if (error) {
    return <h2>{error}</h2>;
  }

  return (
    <>
      <h1 className="title">Batch Tracking Dashboard</h1>

      <div className="summary">
        <div className="card">
          <p>Total</p>
          <h2>{total}</h2>
        </div>

        <div className="card">
          <p>Queued</p>
          <h2>{queued}</h2>
        </div>

        <div className="card">
          <p>Processing</p>
          <h2>{processing}</h2>
        </div>

        <div className="card">
          <p>Completed</p>
          <h2>{completed}</h2>
        </div>

        <div className="card">
          <p>Failed</p>
          <h2>{failed}</h2>
        </div>
      </div>

      <div className="controls">
        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
        >
          <option value="">All Status</option>
          <option value="queued">Queued</option>
          <option value="processing">Processing</option>
          <option value="completed">Completed</option>
          <option value="failed">Failed</option>
        </select>

        <button onClick={fetchBatches}>Refresh</button>
      </div>

      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Sample ID</th>
            <th>Batch Type</th>
            <th>Submitted By</th>
            <th>Status</th>
            <th>Result</th>
          </tr>
        </thead>

        <tbody>
          {filteredBatches.length > 0 ? (
            filteredBatches.map((batch) => (
              <tr key={batch.id}>
                <td>{batch.id}</td>
                <td>{batch.sample_id}</td>
                <td>{batch.batch_type}</td>
                <td>{batch.submitted_by}</td>

                <td>
                  <span className={`status ${batch.status}`}>
                    {batch.status}
                  </span>
                </td>

                <td>{batch.result ?? "-"}</td>
              </tr>
            ))
          ) : (
            <tr>
              <td colSpan="6" style={{ textAlign: "center" }}>
                No batches found.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </>
  );
}

export default BatchList;