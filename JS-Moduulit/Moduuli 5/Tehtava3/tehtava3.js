"use strict";
const form = document.querySelector("#show");
const result = document.querySelector("#result");

form.addEventListener("submit", function(evt) {
    evt.preventDefault();

    const value = document.querySelector("#query").value;

    fetch(`https://api.tvmaze.com/search/shows?q=${value}`)
      .then(function(response) {
        return response.json();
      })
      .then(function(data) {

        result.innerHTML = "";

          data.forEach(function(tvShow) {
            const arti = document.createElement("article");
            const head = document.createElement("h2");
            const link = document.createElement("a");
            const imag = document.createElement("img");
            const summ = document.createElement("div")

            head.textContent = tvShow.show.name

            link.href = tvShow.show.url;
            link.textContent = "View details";
            link.target = "_blank"
            imag.src = tvShow.show.image?.medium || "";
            imag.alt = tvShow.show.name
            summ.innerHTML = tvShow.show.summary || "No summary available."

            arti.appendChild(head);
            arti.appendChild(link);
            arti.appendChild(imag);
            arti.appendChild(summ);
            result.appendChild(arti);
            });
        })
        .catch(error => {
            console.log(error);
        });
});