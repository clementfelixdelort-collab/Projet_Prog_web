function changerTheme() {
    document.body.classList.toggle("white");
    document.querySelector("header").classList.toggle("white");
    document.querySelector("footer").classList.toggle("white");
    document.querySelector("#menu").classList.toggle("white");
    document.querySelector("#noCompte").classList.toggle("white");
}
let choix = "";

function selectionnerOption() {
    choix = document.getElementById("menu").value;
    console.log(choix);
}