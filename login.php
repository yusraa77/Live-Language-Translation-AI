<?php
require_once('header.php');

$registered = isset($_GET['registered']) && $_GET['registered'] === '1';
$error = trim($_GET['error'] ?? '');
?>

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap" rel="stylesheet">

<style>
.error-message {
    display: block;
    color: #dc3545;
    font-size: 13px;
    margin-top: 6px;
    min-height: 18px;
}

.form-error {
    display: block;
    color: #dc3545;
    background: #fff5f5;
    border: 1px solid #f5c2c7;
    border-radius: 6px;
    padding: 10px 12px;
    margin-bottom: 15px;
    font-size: 14px;
}

.success-message {
    color: #198754;
    background: #eaf8ef;
    border: 1px solid #b7e4c7;
    border-radius: 6px;
    padding: 10px 12px;
    margin-bottom: 15px;
    font-size: 14px;
}
</style>

<div class="form-box card">
    <h2>Login</h2>

    <form action="backend/access.php" method="post" id="loginForm" novalidate>
        <input type="email" id="emailLogin" placeholder="Email" name="email">
        <small class="error-message" id="emailError"></small>
        <input type="password" id="passwordLogin" placeholder="Password" name="password">
        <small class="error-message" id="passwordError"></small>

        <!-- General Error -->
        <div class="form-error" id="formError" style="display:none;"></div>
        <input type="hidden" name="login" value="1">

        <button class="btn" type="submit" id="loginButton">Login</button>
    </form>
</div>


<script>
const loginForm = document.getElementById('loginForm');

const emailInput = document.getElementById('emailLogin');
const passwordInput = document.getElementById('passwordLogin');

const emailError = document.getElementById('emailError');
const passwordError = document.getElementById('passwordError');

const formError = document.getElementById('formError');
const loginButton = document.getElementById('loginButton');


/*
|--------------------------------------------------------------------------
| Set Error
|--------------------------------------------------------------------------
*/

function setError(input, errorElement, message) {

    input.classList.remove('input-success');
    input.classList.add('input-error');

    errorElement.textContent = message;
}


/*
|--------------------------------------------------------------------------
| Set Success
|--------------------------------------------------------------------------
*/

function setSuccess(input, errorElement) {

    input.classList.remove('input-error');
    input.classList.add('input-success');

    errorElement.textContent = '';
}


/*
|--------------------------------------------------------------------------
| Clear Validation
|--------------------------------------------------------------------------
*/

function clearValidation(input, errorElement) {

    input.classList.remove('input-error');
    input.classList.remove('input-success');

    errorElement.textContent = '';
}


/*
|--------------------------------------------------------------------------
| Validate Email
|--------------------------------------------------------------------------
*/

function validateEmail() {

    const email = emailInput.value.trim();

    if (email === '') {

        setError(
            emailInput,
            emailError,
            'Email is required.'
        );

        return false;
    }

    if (!emailInput.checkValidity()) {

        setError(
            emailInput,
            emailError,
            'Please enter a valid email address.'
        );

        return false;
    }

    if (email.length > 150) {

        setError(
            emailInput,
            emailError,
            'Email must not exceed 150 characters.'
        );

        return false;
    }

    setSuccess(
        emailInput,
        emailError
    );

    return true;
}


/*
|--------------------------------------------------------------------------
| Validate Password
|--------------------------------------------------------------------------
*/

function validatePassword() {

    const password = passwordInput.value;

    if (password === '') {

        setError(
            passwordInput,
            passwordError,
            'Password is required.'
        );

        return false;
    }

    if (password.length < 8) {

        setError(
            passwordInput,
            passwordError,
            'Password must be at least 8 characters.'
        );

        return false;
    }

    if (password.length > 100) {

        setError(
            passwordInput,
            passwordError,
            'Password must not exceed 100 characters.'
        );

        return false;
    }

    setSuccess(
        passwordInput,
        passwordError
    );

    return true;
}


/*
|--------------------------------------------------------------------------
| Live Validation
|--------------------------------------------------------------------------
*/

emailInput.addEventListener('input', function() {

    if (emailInput.value.trim() !== '') {
        validateEmail();
    } else {
        clearValidation(emailInput, emailError);
    }

});


passwordInput.addEventListener('input', function() {

    if (passwordInput.value !== '') {
        validatePassword();
    } else {
        clearValidation(passwordInput, passwordError);
    }

});


/*
|--------------------------------------------------------------------------
| Submit
|--------------------------------------------------------------------------
*/

loginForm.addEventListener('submit', function(event) {

    formError.style.display = 'none';
    formError.textContent = '';

    const validEmail = validateEmail();
    const validPassword = validatePassword();

    if (!validEmail || !validPassword) {

        event.preventDefault();

        formError.textContent =
            'Please correct the errors above and try again.';

        formError.style.display = 'block';

        return;
    }


    /*
    |--------------------------------------------------------------------------
    | Prevent Double Submit
    |--------------------------------------------------------------------------
    */

    loginButton.disabled = true;
    loginButton.textContent = 'Signing in...';

});
</script>


<?php include 'footer.php'; ?>