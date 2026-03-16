import { useEffect, useState } from "react";
import { getResource } from "../services/api";

function Customers() {
  const [customers, setCustomers] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchCustomers() {
      try {
        const data = await getResource("/customers/");
        setCustomers(data);
      } catch (err) {
        setError(err.message);
      }
    }

    fetchCustomers();
  }, []);

  if (error) return <p>Error: {error}</p>;

  return (
    <div>
      <h1>Customers</h1>
      {customers.map((c) => (
        <div key={c.id}>
          <p>{c.name}</p>
          <p>{c.email}</p>
          <p>{c.phone_number}</p>
          <p>{c.address}</p>
        </div>
      ))}
    </div>
  );
}

export default Customers;