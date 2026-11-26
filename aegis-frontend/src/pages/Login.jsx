import { useState } from "react";
import axios from "axios";

export default function Login() {

  const [username, setUsername] =
    useState("");

  const [password, setPassword] =
    useState("");

  const login = async () => {

    const response =
      await axios.post(
        "http://127.0.0.1:8000/api/login",
        {
          username,
          password,
        }
      );

    localStorage.setItem(
      "token",
      response.data.access_token
    );

    window.location.href = "/";
  };
  return (

    <div>

      <h1>
        Login
      </h1>

      <input
        placeholder="Username"
        value={username}
        onChange={(e) =>
          setUsername(
            e.target.value
          )
        }
      />

      <br />

      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) =>
          setPassword(
            e.target.value
          )
        }
      />

      <br />

      <button
        onClick={login}
      >
        Login
      </button>

    </div>

  );
}