<?php
    include 'header.php'; 

    $registered = isset($_GET['registered']) && $_GET['registered'] == '1';
    $error = $_GET['error'] ?? '';
?>

<style>
/* ==========================================
   Validation
========================================== */

.error-message {
    display: block;
    color: #dc3545;
    font-size: 13px;
    margin-top: 6px;
    min-height: 18px;
}

.input-error {
    border: 1px solid #dc3545 !important;
    background-color: #fff8f8;
}

.input-success {
    border: 1px solid #28a745 !important;
}


/* ==========================================
   General Error
========================================== */

.form-error {
    display: none;
    background: #fff5f5;
    border: 1px solid #f5c2c7;
    color: #dc3545;
    padding: 12px 15px;
    border-radius: 6px;
    margin-bottom: 20px;
    font-size: 14px;
}
</style>

<div class="form-box card">
    <h2>Register</h2>

    <form action="backend/access.php" method="post" id="signupForm" novalidate>
        <input type="text" placeholder="Username" name="username" id="username" class="input_form">
        <small class="error-message" id="usernameError">
        </small>
        <input type="email" placeholder="Email" name="email" id="email" class="input_form">
        <small class="error-message" id="emailError">
        </small>
        <input type="password" placeholder="Password" name="password" id="password" class="input_form"
            autocomplete="new-password">
        <small class="error-message" id="passwordError">
        </small>

        <div id="formError" class="form-error">
        </div>

        <input type="hidden" name="signup" value="1">

        <button class="btn" type="submit" id="signupButton">Register</button>
    </form>
</div>

<?php include 'footer.php'; ?>

<script>
// ======================================================
// Elements
// ======================================================

const form = document.getElementById('signupForm');

const username = document.getElementById('username');
const email = document.getElementById('email');
const password = document.getElementById('password');

const signupButton =
    document.getElementById('signupButton');

const formError =
    document.getElementById('formError');


// ======================================================
// Helper Functions
// ======================================================

function setError(input, errorElement, message) {

    input.classList.remove('input-success');

    input.classList.add('input-error');

    errorElement.textContent = message;
}


function setSuccess(input, errorElement) {

    input.classList.remove('input-error');

    input.classList.add('input-success');

    errorElement.textContent = '';
}


function clearValidation(input, errorElement) {

    input.classList.remove(
        'input-error',
        'input-success'
    );

    errorElement.textContent = '';
}


// ======================================================
// Username Validation
// ======================================================

function validateUsername() {

    const value = username.value.trim();

    const error =
        document.getElementById('usernameError');


    if (value === '') {

        setError(
            username,
            error,
            'Please enter your username.'
        );

        return false;
    }


    if (value.length < 3) {

        setError(
            username,
            error,
            'Username must be at least 3 characters.'
        );

        return false;
    }


    if (value.length > 50) {

        setError(
            username,
            error,
            'Username cannot exceed 50 characters.'
        );

        return false;
    }


    const usernameRegex =
        /^[a-zA-Z0-9_ ]+$/;


    if (!usernameRegex.test(value)) {

        setError(
            username,
            error,
            'Username can contain only letters, numbers, spaces and _.'
        );

        return false;
    }


    setSuccess(username, error);

    return true;
}


// ======================================================
// Email Validation
// ======================================================

function validateEmail() {

    const value = email.value.trim();

    const error =
        document.getElementById('emailError');


    if (value === '') {

        setError(
            email,
            error,
            'Please enter your email address.'
        );

        return false;
    }


    if (!email.checkValidity()) {

        setError(
            email,
            error,
            'Please enter a valid email address.'
        );

        return false;
    }


    if (value.length > 150) {

        setError(
            email,
            error,
            'Email cannot exceed 150 characters.'
        );

        return false;
    }


    setSuccess(email, error);

    return true;
}



// ======================================================
// Password Validation
// ======================================================

function validatePassword() {

    const value = password.value;

    const error =
        document.getElementById('passwordError');


    if (value === '') {

        setError(
            password,
            error,
            'Please enter a password.'
        );

        return false;
    }


    if (value.length < 8) {

        setError(
            password,
            error,
            'Password must be at least 8 characters.'
        );

        return false;
    }


    if (value.length > 100) {

        setError(
            password,
            error,
            'Password cannot exceed 100 characters.'
        );

        return false;
    }


    setSuccess(password, error);

    return true;
}


// ======================================================
// Live Validation
// ======================================================

username.addEventListener('input', function() {

    if (username.value.length > 0) {

        validateUsername();

    } else {

        clearValidation(
            username,
            document.getElementById('usernameError')
        );
    }

});


email.addEventListener('input', function() {

    if (email.value.length > 0) {

        validateEmail();

    } else {

        clearValidation(
            email,
            document.getElementById('emailError')
        );
    }

});



password.addEventListener('input', function() {

    if (password.value.length > 0) {

        validatePassword();

    } else {

        clearValidation(
            password,
            document.getElementById('passwordError')
        );
    }

});


// ======================================================
// Submit
// ======================================================

form.addEventListener('submit', function(event) {

    event.preventDefault();


    formError.style.display = 'none';

    formError.textContent = '';


    const usernameValid =
        validateUsername();

    const emailValid =
        validateEmail();

    const passwordValid =
        validatePassword();


    if (
        !usernameValid ||
        !emailValid ||
        !passwordValid
    ) {

        formError.textContent =
            'Please correct the errors above and try again.';

        formError.style.display = 'block';

        return;
    }


    // Prevent double submit
    signupButton.disabled = true;

    signupButton.textContent =
        'Creating Account...';


    // Submit
    form.submit();

});
</script>