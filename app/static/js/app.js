document.addEventListener("DOMContentLoaded", () => {
    // --- LOGIN ---
    const loginForm = document.getElementById("loginForm");
    if (loginForm) {
        loginForm.addEventListener("submit", async (event) => {
            event.preventDefault();
            const formData = new FormData(loginForm);
            const data = {
                email: formData.get("email"),
                password: formData.get("password")
            };

            try {
                const response = await fetch("/auth/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (response.ok) {
                    localStorage.setItem("token", result.access_token);
                    document.getElementById("loginMessage").innerText = "Connexion réussie";
                    window.location.href = "/dashboard";
                } else {
                    document.getElementById("loginMessage").innerText = result.detail || "Erreur de connexion";
                }
            } catch (error) {
                document.getElementById("loginMessage").innerText = "Erreur serveur";
            }
        });
    }

    // --- REGISTER ---
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", async (event) => {
            event.preventDefault();
            const formData = new FormData(registerForm);
            const data = {
                username: formData.get("username"),
                email: formData.get("email"),
                password: formData.get("password")
            };

            try {
                const response = await fetch("/auth/register", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (response.ok) {
                    document.getElementById("registerMessage").innerText = "Inscription réussie";
                    window.location.href = "/login";
                } else {
                    document.getElementById("registerMessage").innerText = result.detail || "Erreur d'inscription";
                }
            } catch (error) {
                document.getElementById("registerMessage").innerText = "Erreur serveur";
            }
        });
    }
});
