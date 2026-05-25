function ThreatTable({ threats }) {

  return (

    <div className="table-container">

      <h2>Threat Logs</h2>

      <table>

        <thead>

          <tr>
            <th>ID</th>
            <th>Type</th>
            <th>Message</th>
            <th>Location</th>
            <th>Severity</th>
          </tr>

        </thead>

        <tbody>

          {threats.map((threat) => (

            <tr key={threat.id}>

              <td>{threat.id}</td>
              <td>{threat.threat_type}</td>
              <td>{threat.message}</td>
              <td>{threat.location}</td>
              <td>{threat.severity}</td>

            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}

export default ThreatTable;