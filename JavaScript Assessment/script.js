const form = document.getElementById("linkForm");
const titleInput = document.getElementById("title");
const urlInput = document.getElementById("url");
const errorText = document.getElementById("error");
const preview = document.getElementById("preview");
const themeBtn = document.getElementById("themeBtn");

let links = JSON.parse(localStorage.getItem("links")) || [];

function saveLinks() {
    localStorage.setItem("links", JSON.stringify(links));
}

function showLinks() {
    preview.innerHTML = "";

    if (links.length == 0) {
        preview.innerHTML = "<p>No links added yet.</p>";
    }

    for (let i = 0; i < links.length; i++) {
        preview.innerHTML += `
            <div class="link-row">
                <a class="link-btn" href="${links[i].url}" target="_blank">${links[i].title}</a>
                <button class="remove-btn" data-index="${i}">Remove</button>
            </div>
        `;
    }
}

form.addEventListener("submit", function (event) {
    event.preventDefault();

    const title = titleInput.value.trim();
    const url = urlInput.value.trim();

    if (title == "" || url == "") {
        errorText.textContent = "Please fill both fields.";
        return;
    }

    if (!url.startsWith("https://")) {
        errorText.textContent = "URL must start with https://";
        return;
    }

    errorText.textContent = "";
    links.push({ title: title, url: url });
    saveLinks();
    showLinks();
    form.reset();
});

preview.addEventListener("click", function (event) {
    if (event.target.className == "remove-btn") {
        links.splice(event.target.dataset.index, 1);
        saveLinks();
        showLinks();
    }
});

function setTheme(theme) {
    if (theme == "dark") {
        document.body.classList.add("dark");
        themeBtn.textContent = "Light Mode";
    } else {
        document.body.classList.remove("dark");
        themeBtn.textContent = "Dark Mode";
    }
}

themeBtn.addEventListener("click", function () {
    if (document.body.classList.contains("dark")) {
        setTheme("light");
        localStorage.setItem("theme", "light");
    } else {
        setTheme("dark");
        localStorage.setItem("theme", "dark");
    }
});

setTheme(localStorage.getItem("theme"));
showLinks();