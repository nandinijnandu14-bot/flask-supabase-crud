let editId = null;


// Load students
async function loadStudents() {

    let response = await fetch('/students');

    let students = await response.json();

    let table = document.getElementById('studentTable');

    table.innerHTML = "";

    students.forEach(student => {

        let row = `
        <tr>
            <td>${student.id}</td>
            <td>${student.name}</td>
            <td>${student.email}</td>
            <td>${student.course}</td>

            <td>
                <button onclick="editStudent(${student.id},
                '${student.name}',
                '${student.email}',
                '${student.course}')">
                Edit
                </button>

                <button onclick="deleteStudent(${student.id})">
                Delete
                </button>
            </td>
        </tr>
        `;

        table.innerHTML += row;

    });

}


// Add or Update student
document
.getElementById('studentForm')
.addEventListener('submit', async function(e) {

    e.preventDefault();

    let name = document.getElementById('name').value;

    let email = document.getElementById('email').value;

    let course = document.getElementById('course').value;

    // UPDATE
    if (editId !== null) {

        await fetch(`/students/${editId}`, {

            method: 'PUT',

            headers: {
                'Content-Type': 'application/json'
            },

            body: JSON.stringify({
                name,
                email,
                course
            })

        });

        editId = null;

    }

    // CREATE
    else {

        await fetch('/students', {

            method: 'POST',

            headers: {
                'Content-Type': 'application/json'
            },

            body: JSON.stringify({
                name,
                email,
                course
            })

        });

    }

    document.getElementById('studentForm').reset();

    loadStudents();

});


// Delete student
async function deleteStudent(id) {

    await fetch(`/students/${id}`, {

        method: 'DELETE'

    });

    loadStudents();

}


// Edit student
function editStudent(id, name, email, course) {

    document.getElementById('name').value = name;

    document.getElementById('email').value = email;

    document.getElementById('course').value = course;

    editId = id;

}


// Load students initially
loadStudents();