<?php

$servername = "localhost";
$username = "root";
$password = "";
$database = "EngineeringCollege";

$conn = new mysqli(
    $servername,
    $username,
    $password,
    $database
);

if ($conn->connect_error) {
    die("Connection Failed: " . $conn->connect_error);
}

$roll_no = $_POST['roll_no'];
$first_name = $_POST['first_name'];
$last_name = $_POST['last_name'];
$gender = $_POST['gender'];
$dob = $_POST['dob'];
$email = $_POST['email'];
$phone = $_POST['phone'];
$address = $_POST['address'];
$dept_id = $_POST['dept_id'];
$admission_year = $_POST['admission_year'];

$sql = "INSERT INTO Students
(
roll_no,
first_name,
last_name,
gender,
dob,
email,
phone,
address,
dept_id,
admission_year
)

VALUES
(
'$roll_no',
'$first_name',
'$last_name',
'$gender',
'$dob',
'$email',
'$phone',
'$address',
'$dept_id',
'$admission_year'
)";

if($conn->query($sql) === TRUE)
{
    echo "
    <h2>Student Saved Successfully</h2>
    <a href='index.html'>Add Another Student</a>
    ";
}
else
{
    echo "Error : " . $conn->error;
}

$conn->close();

?>