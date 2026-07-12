
const API_URL = '/api/auth';

async function handleRegister(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());

    try {
        const response = await fetch(`${API_URL}/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            alert('Registration successful! Please login.');
            window.location.href = '/login';
        } else {
            const err = await response.json();
            alert(`Error: ${err.detail}`);
        }
    } catch (error) {
        console.error('Registration failed', error);
    }
}

async function handleLogin(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const params = new URLSearchParams();
    params.append('username', formData.get('email'));
    params.append('password', formData.get('password'));

    try {
        const response = await fetch(`${API_URL}/token`, {
            method: 'POST',
            body: params
        });

        if (response.ok) {
            const result = await response.json();
            localStorage.setItem('token', result.access_token);
            window.location.href = '/dashboard';
        } else {
            alert('Login failed. Check credentials.');
        }
    } catch (error) {
        console.error('Login failed', error);
    }
}

document.getElementById('register-form')?.addEventListener('submit', handleRegister);
document.getElementById('login-form')?.addEventListener('submit', handleLogin);
