import React, { useState } from "react";

export default function Register() {
  const [formData, setFormData] = useState({
    username: "",
    firstName: "",
    lastName: "",
    email: "",
    password: "",
  });

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    // Connect this handler to your Django registration API when it is available.
    console.log("Registration form submitted", formData);
  };

  return (
    <main className="signup-page">
      <style>{`
        .signup-page {
          min-height: 100vh;
          display: flex;
          align-items: center;
          justify-content: center;
          padding: 32px 16px;
          background: linear-gradient(135deg, #eef2ff 0%, #f8fafc 100%);
          font-family: Arial, sans-serif;
          box-sizing: border-box;
        }
        .signup-card {
          width: 100%;
          max-width: 440px;
          padding: 36px;
          background: #fff;
          border: 1px solid #e5e7eb;
          border-radius: 16px;
          box-shadow: 0 12px 35px rgba(15, 23, 42, .09);
          box-sizing: border-box;
        }
        .signup-card h1 {
          margin: 0 0 8px;
          color: #111827;
          text-align: center;
          font-size: 28px;
        }
        .signup-subtitle {
          margin: 0 0 28px;
          color: #6b7280;
          text-align: center;
          font-size: 14px;
        }
        .signup-field { margin-bottom: 17px; }
        .signup-field label {
          display: block;
          margin-bottom: 7px;
          color: #374151;
          font-size: 14px;
          font-weight: 600;
        }
        .signup-field input {
          width: 100%;
          padding: 12px 13px;
          border: 1px solid #d1d5db;
          border-radius: 8px;
          outline: none;
          font-size: 15px;
          box-sizing: border-box;
        }
        .signup-field input:focus {
          border-color: #4f46e5;
          box-shadow: 0 0 0 3px rgba(79, 70, 229, .12);
        }
        .signup-button {
          width: 100%;
          margin-top: 8px;
          padding: 13px;
          border: 0;
          border-radius: 8px;
          background: #4f46e5;
          color: white;
          font-size: 16px;
          font-weight: 700;
          cursor: pointer;
        }
        .signup-button:hover { background: #4338ca; }
        @media (max-width: 480px) {
          .signup-card { padding: 26px 20px; }
        }
      `}</style>

      <section className="signup-card" aria-labelledby="signup-title">
        <h1 id="signup-title">Sign-up</h1>
        <p className="signup-subtitle">Create your account</p>

        <form onSubmit={handleSubmit}>
          <div className="signup-field">
            <label htmlFor="username">Username</label>
            <input id="username" name="username" type="text" value={formData.username} onChange={handleChange} placeholder="Enter your username" autoComplete="username" required />
          </div>

          <div className="signup-field">
            <label htmlFor="firstName">First Name</label>
            <input id="firstName" name="firstName" type="text" value={formData.firstName} onChange={handleChange} placeholder="Enter your first name" autoComplete="given-name" required />
          </div>

          <div className="signup-field">
            <label htmlFor="lastName">Last Name</label>
            <input id="lastName" name="lastName" type="text" value={formData.lastName} onChange={handleChange} placeholder="Enter your last name" autoComplete="family-name" required />
          </div>

          <div className="signup-field">
            <label htmlFor="email">Email</label>
            <input id="email" name="email" type="email" value={formData.email} onChange={handleChange} placeholder="Enter your email" autoComplete="email" required />
          </div>

          <div className="signup-field">
            <label htmlFor="password">Password</label>
            <input id="password" name="password" type="password" value={formData.password} onChange={handleChange} placeholder="Create a password" autoComplete="new-password" required />
          </div>

          <button className="signup-button" type="submit">Register</button>
        </form>
      </section>
    </main>
  );
}
