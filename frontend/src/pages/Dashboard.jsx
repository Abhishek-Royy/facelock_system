import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

function Dashboard() {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);

  useEffect(() => {
    const data = JSON.parse(
      localStorage.getItem("user")
    );

    if (!data) {
      navigate("/");
    }

    setUser(data);
  }, []);

  const logout = () => {
    localStorage.removeItem("user");
    navigate("/");
  };

  return (
    <div className="min-h-screen bg-slate-900 flex justify-center items-center">
      <div className="bg-white p-10 rounded-3xl shadow-2xl w-[400px] text-center">

        <img
          src={user?.image}
          alt="profile"
          className="w-36 h-36 rounded-full mx-auto border-4 border-blue-500"
        />

        <h1 className="text-3xl font-bold mt-5">
          Welcome
        </h1>

        <h2 className="text-xl text-gray-700 mt-2">
          {user?.name}
        </h2>

        <p className="mt-4 text-gray-500">
          Face Authentication Successful
        </p>

        <button
          onClick={logout}
          className="mt-8 bg-red-500 text-white px-6 py-2 rounded-xl"
        >
          Logout
        </button>
      </div>
    </div>
  );
}

export default Dashboard;