import { useState } from "react";
import Camera from "../components/Camera";
import axios from "axios";

function Registration() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [image, setImage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const response = await axios.post(
        "http://localhost/api/register",
        // "http://localhost:8000/register",
        {
          name,
          email,
          image,
        }
      );

      alert(response.data.message);
    } catch (error) {
      console.log(error);
    }
  };

  return (
    <div>
      <h1>Register</h1>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Enter Name"
          onChange={(e) => setName(e.target.value)}
        />

        <br />
        <br />

        <input
          type="email"
          placeholder="Enter Email"
          onChange={(e) => setEmail(e.target.value)}
        />

        <br />
        <br />

        <Camera setImage={setImage} />

        <br />

        <button type="submit">Register</button>
      </form>
    </div>
  );
}

export default Registration;