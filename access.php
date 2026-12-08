<?php

require_once('db.php');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header("Location: ../login.php");
    exit;
}

/*
|--------------------------------------------------------------------------
| SIGN UP
|--------------------------------------------------------------------------
*/

if (isset($_POST['signup'])) {

    $username = trim($_POST['username'] ?? '');
    $email    = trim($_POST['email'] ?? '');
    $password = $_POST['password'] ?? '';

    $errors = [];

    // Username validation
    if ($username === '') {
        $errors[] = 'Username is required.';
    } elseif (strlen($username) < 3) {
        $errors[] = 'Username must be at least 3 characters.';
    } elseif (strlen($username) > 50) {
        $errors[] = 'Username must not exceed 50 characters.';
    } elseif (!preg_match('/^[a-zA-Z0-9_ ]+$/', $username)) {
        $errors[] = 'Username can only contain letters, numbers, spaces and underscores.';
    }

    // Email validation
    if ($email === '') {
        $errors[] = 'Email is required.';
    } elseif (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        $errors[] = 'Please enter a valid email address.';
    } elseif (strlen($email) > 150) {
        $errors[] = 'Email must not exceed 150 characters.';
    }


    // Password validation
    if ($password === '') {
        $errors[] = 'Password is required.';
    } elseif (strlen($password) < 8) {
        $errors[] = 'Password must be at least 8 characters.';
    } elseif (strlen($password) > 100) {
        $errors[] = 'Password must not exceed 100 characters.';
    }

    // Stop if validation failed
    if (!empty($errors)) {

        $message = implode(' ', $errors);

        header(
            "Location: ../signup.php?error=" .
            urlencode($message)
        );

        exit;
    }

    /*
    |--------------------------------------------------------------------------
    | Check if email already exists
    |--------------------------------------------------------------------------
    */

    $stmt = mysqli_prepare(
        $con,
        "SELECT id FROM users WHERE email = ? LIMIT 1"
    );

    mysqli_stmt_bind_param($stmt, "s", $email);
    mysqli_stmt_execute($stmt);
    mysqli_stmt_store_result($stmt);

    if (mysqli_stmt_num_rows($stmt) > 0) {

        mysqli_stmt_close($stmt);

        header(
            "Location: ../register.php?error=" .
            urlencode("This email address is already registered.")
        );

        exit;
    }

    mysqli_stmt_close($stmt);

    /*
    |--------------------------------------------------------------------------
    | Hash Password
    |--------------------------------------------------------------------------
    */

    $hashedPassword = password_hash(
        $password,
        PASSWORD_DEFAULT
    );

    /*
    |--------------------------------------------------------------------------
    | Default User Type
    |--------------------------------------------------------------------------
    |
    | 0 = Normal User
    | 1 = Admin
    |
    */

    $type = 0;

    /*
    |--------------------------------------------------------------------------
    | Insert User
    |--------------------------------------------------------------------------
    */

    $stmt = mysqli_prepare(
        $con,
        "INSERT INTO users
        (username, email, password, type)
        VALUES (?, ?, ?, ?)"
    );

    mysqli_stmt_bind_param(
        $stmt,
        "sssi",
        $username,
        $email,
        $hashedPassword,
        $type
    );

    if (mysqli_stmt_execute($stmt)) {

        mysqli_stmt_close($stmt);

        header(
            "Location: ../login.php?registered=1"
        );

        exit;
    }

    mysqli_stmt_close($stmt);

    header(
        "Location: ../register.php?error=" .
        urlencode("Registration failed. Please try again.")
    );

    exit;
}


/*
|--------------------------------------------------------------------------
| LOGIN
|--------------------------------------------------------------------------
*/

if (isset($_POST['login'])) {

    $email    = trim($_POST['email'] ?? '');
    $password = $_POST['password'] ?? '';

    /*
    |--------------------------------------------------------------------------
    | Validation
    |--------------------------------------------------------------------------
    */

    if ($email === '') {

        header(
            "Location: ../login.php?error=" .
            urlencode("Email is required.")
        );

        exit;
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {

        header(
            "Location: ../login.php?error=" .
            urlencode("Please enter a valid email address.")
        );

        exit;
    }

    if ($password === '') {

        header(
            "Location: ../login.php?error=" .
            urlencode("Password is required.")
        );

        exit;
    }

    /*
    |--------------------------------------------------------------------------
    | Get User
    |--------------------------------------------------------------------------
    */

    $stmt = mysqli_prepare(
        $con,
        "SELECT id, username, email, password, type
         FROM users
         WHERE email = ?
         LIMIT 1"
    );

    mysqli_stmt_bind_param($stmt, "s", $email);
    mysqli_stmt_execute($stmt);

    $result = mysqli_stmt_get_result($stmt);

    if (!$result || mysqli_num_rows($result) === 0) {

        mysqli_stmt_close($stmt);

        header(
            "Location: ../login.php?error=" .
            urlencode("Invalid email or password.")
        );

        exit;
    }

    $user = mysqli_fetch_assoc($result);

    mysqli_stmt_close($stmt);

    /*
    |--------------------------------------------------------------------------
    | Verify Password
    |--------------------------------------------------------------------------
    */

    if (!password_verify($password, $user['password'])) {

        header(
            "Location: ../login.php?error=" .
            urlencode("Invalid email or password.")
        );

        exit;
    }

    /*
    |--------------------------------------------------------------------------
    | Start Session
    |--------------------------------------------------------------------------
    */

    session_start();

    session_regenerate_id(true);

    $_SESSION['user_id']  = $user['id'];
    $_SESSION['username'] = $user['username'];
    $_SESSION['email']    = $user['email'];
    $_SESSION['type']     = $user['type'];

    /*
    |--------------------------------------------------------------------------
    | Redirect According to User Type
    |--------------------------------------------------------------------------
    */

    if ((int)$user['type'] === 0) {

        header("Location: ../user/index.php");
        exit;

    } elseif ((int)$user['type'] === 1) {

        header("Location: ../admin/index.php");
        exit;

    } else {

        session_unset();
        session_destroy();

        header(
            "Location: ../login.php?error=" .
            urlencode("Invalid user type.")
        );

        exit;
    }
}


if (isset($_POST['delete_user'])) {

    $userId = intval($_POST['user_id']);

    if ($userId <= 0) {
        header("Location: ../admin/users.php?error=Invalid user");
        exit;
    }

    $sql = "DELETE FROM users WHERE id = $userId LIMIT 1";

    if (mysqli_query($con, $sql)) {

        header("Location: ../admin/users.php?deleted=1");
        exit;

    } else {

        header(
            "Location: ../admin/users.php?error="
            . urlencode("Failed to delete user.")
        );

        exit;
    }
}

/*
|--------------------------------------------------------------------------
| No Valid Action
|--------------------------------------------------------------------------
*/

header("Location: ../login.php");
exit;