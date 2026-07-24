// import { useState } from "react";
// import Camera from "../components/Camera";
// import axios from "axios";
// import { Link } from "react-router-dom";

// function Login() {
//   const [image, setImage] = useState("");

//   const handleLogin = async () => {
//     try {
//       const response = await axios.post(
//         "http://localhost:8000/login",
//         {
//           image,
//         }
//       );

//       alert(response.data.message);
//     } catch (error) {
//       console.log(error);
//     }
//   };

//   return (
//     <div>
//       <h1>FaceLock Login</h1>

//       <Camera setImage={setImage} />

//       <br />

//       <button onClick={handleLogin}>
//         Login
//       </button>

//       <br />
//       <br />

//       <Link to="/register">
//         Don't have an account? Register
//       </Link>
//     </div>
//   );
// }

// export default Login;

import { useState } from "react";
import Camera from "../components/Camera";
import axios from "axios";
import { Link, useNavigate } from "react-router-dom";

function Login() {
  const [image, setImage] = useState("");
  const navigate = useNavigate();

  const handleLogin = async () => {
    try {
      const response = await axios.post(
        "http://localhost/api/login",
        // "http://localhost:8000/login",
        {
          image,
        }
      );

      console.log(response.data);

      if (response.data.success) {
        // Save user details
        localStorage.setItem(
          "user",
          JSON.stringify(response.data.user)
        );

        // Optional success message
        alert(response.data.message);

        // Redirect to Dashboard
        navigate("/dashboard");
      } else {
        alert(response.data.message);
      }
    } catch (error) {
      console.log(error);
      alert("Login Failed!");
    }
  };

  return (
    <div className="min-h-screen flex flex-col justify-center items-center bg-slate-900 text-white">
      <h1 className="text-4xl font-bold mb-8">
        FaceLock Login
      </h1>

      <Camera setImage={setImage} />

      <button
        onClick={handleLogin}
        className="mt-6 px-6 py-3 bg-blue-600 rounded-xl hover:bg-blue-700"
      >
        Login
      </button>

      <div className="mt-6">
        <Link
          to="/register"
          className="text-blue-400 hover:underline"
        >
          Don't have an account? Register
        </Link>
      </div>
    </div>
  );
}

export default Login;