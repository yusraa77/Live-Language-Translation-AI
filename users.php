<?php
require_once('header.php');
include_once('../backend/db.php');
// get users from the database
$users = getUsers();

function getUsers()
{
    global $con;

    $sql = "
        SELECT
            id,
            username,
            email,
            type
        FROM users
        WHERE type != '1'
        ORDER BY id DESC
    ";

    $result = mysqli_query($con, $sql);

    $users = [];

    while ($row = mysqli_fetch_assoc($result)) {
        $users[] = $row;
    }

    return $users;
}
?>

<style>
/* ==========================================
    Delete Modal
    ========================================== */

.modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.45);

    display: flex;
    justify-content: center;
    align-items: center;

    z-index: 9999;
}

.delete-modal {
    background: white;
    width: 400px;
    max-width: 90%;
    padding: 30px;
    border-radius: 10px;
    text-align: center;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
}

.delete-icon {
    width: 50px;
    height: 50px;
    margin: 0 auto 15px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 50%;

    background: #fff0f0;
    color: #dc3545;

    font-size: 25px;
    font-weight: bold;
}

.delete-modal h3 {
    margin-bottom: 10px;
}

.delete-warning {
    color: #dc3545;
    font-size: 13px;
}

.modal-actions {
    display: flex;
    justify-content: center;
    gap: 10px;
    margin-top: 25px;
}
</style>

<!-- Main -->
<div class="main">
    <h2>Manage Users</h2>

    <div class="card">

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Username</th>
                    <th>Email</th>
                    <th>Action</th>
                </tr>
            </thead>

            <tbody id="usersTable">

                <?php if (!empty($users)): ?>
                <?php foreach ($users as $user): ?>
                <!-- Example Row -->
                <tr>
                    <td><?php echo $user['id']; ?></td>
                    <td><?php echo $user['username']; ?></td>
                    <td><?php echo $user['email']; ?></td>
                    <td>
                        <button type="button" class="btn btn-delete" onclick="openDeleteModal(
                                            <?= $user['id'] ?>,
                                            '<?= htmlspecialchars(
                                                $user['username'],
                                                ENT_QUOTES
                                            ) ?>'
                                        )">
                            Delete</button>
                    </td>
                </tr>
                <?php endforeach; ?>
                <?php else: ?>

                <tr>
                    <td colspan="6" class="empty-table">
                        No users found.
                    </td>
                </tr>
                <?php endif; ?>

            </tbody>
        </table>

    </div>
</div>

</div>

<!-- ==========================================
     Delete Confirmation Modal
========================================== -->

<div id="deleteModal" class="modal-overlay" style="display:none;">

    <div class="delete-modal">

        <div class="delete-icon">
            !
        </div>

        <h3>Delete User?</h3>

        <p>
            Are you sure you want to delete
            <strong id="deleteUserName"></strong>?
        </p>

        <p class="delete-warning">
            This action cannot be undone.
        </p>


        <div class="modal-actions">

            <button type="button" class="btn btn-cancel" onclick="closeDeleteModal()">
                Cancel
            </button>


            <form method="post" action="../backend/access.php" id="deleteUserForm">

                <input type="hidden" name="user_id" id="deleteUserId">

                <button type="submit" name="delete_user" class="btn btn-delete">
                    Delete User
                </button>

            </form>

        </div>

    </div>

</div>

<script src="https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js"></script>

<script>
let deleteUserId = null;


// ==========================================
// Open Delete Modal
// ==========================================

function openDeleteModal(id, username) {

    deleteUserId = id;

    document.getElementById('deleteUserId').value = id;

    document.getElementById('deleteUserName').textContent =
        username;

    document.getElementById('deleteModal').style.display =
        'flex';
}


// ==========================================
// Close Delete Modal
// ==========================================

function closeDeleteModal() {

    document.getElementById('deleteModal').style.display =
        'none';

}


// ==========================================
// Close when clicking outside
// ==========================================

document.getElementById('deleteModal').addEventListener(
    'click',
    function(event) {

        if (event.target === this) {
            closeDeleteModal();
        }

    }
);
</script>

<?php include 'footer.php'; ?>