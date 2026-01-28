const countryStateCity = {
    India: {
        Telangana: ["Hyderabad", "Warangal"],
        Karnataka: ["Bangalore", "Mysore"]
    },
    USA: {
        Texas: ["Dallas", "Austin"],
        California: ["Los Angeles", "San Francisco"]
    }
};

const form = document.getElementById("registrationForm");
const submitBtn = document.getElementById("submitBtn");

document.getElementById("country").addEventListener("change", function () {
    const state = document.getElementById("state");
    state.innerHTML = "<option value=''>Select</option>";
    const city = document.getElementById("city");
    city.innerHTML = "<option value=''>Select</option>";

    if (this.value) {
        Object.keys(countryStateCity[this.value]).forEach(s => {
            state.innerHTML += `<option value="${s}">${s}</option>`;
        });
    }
});

document.getElementById("state").addEventListener("change", function () {
    const city = document.getElementById("city");
    city.innerHTML = "<option value=''>Select</option>";

    const country = document.getElementById("country").value;
    if (country && this.value) {
        countryStateCity[country][this.value].forEach(c => {
            city.innerHTML += `<option value="${c}">${c}</option>`;
        });
    }
});

form.addEventListener("input", validateForm);

function validateForm() {
    let valid = true;

    function check(id, errorId, message) {
        const field = document.getElementById(id);
        if (!field.value) {
            document.getElementById(errorId).innerText = message;
            field.classList.add("error-border");
            valid = false;
        } else {
            document.getElementById(errorId).innerText = "";
            field.classList.remove("error-border");
        }
    }

    check("firstName", "firstNameError", "First name required");
    check("lastName", "lastNameError", "Last name required");
    check("email", "emailError", "Email required");
    check("phone", "phoneError", "Phone required");

    const password = document.getElementById("password").value;
    const confirm = document.getElementById("confirmPassword").value;

    if (password.length < 6) {
        document.getElementById("passwordError").innerText = "Password too weak";
        valid = false;
    } else {
        document.getElementById("passwordError").innerText = "";
    }

    if (password !== confirm) {
        document.getElementById("confirmPasswordError").innerText = "Passwords do not match";
        valid = false;
    } else {
        document.getElementById("confirmPasswordError").innerText = "";
    }

    if (!document.getElementById("terms").checked) {
        document.getElementById("termsError").innerText = "Accept terms";
        valid = false;
    } else {
        document.getElementById("termsError").innerText = "";
    }

    submitBtn.disabled = !valid;
}

form.addEventListener("submit", function (e) {
    e.preventDefault();
    document.getElementById("successMessage").innerText =
        "Registration Successful! Your profile has been submitted successfully.";
    form.reset();
    submitBtn.disabled = true;
});
