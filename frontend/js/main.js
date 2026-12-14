import { pedir } from "./api.js";
import { cargarLista } from "./catalogo.js";
import { cargarEjemplares } from "./ejemplares.js";
import { cargarJuegos } from "./juegos.js";
import { cargarPrestamos } from "./prestamos.js";
import { cargarSocios } from "./socios.js";
import { intentar, leerFormulario, llenarSelect, llenarSugerencias, mostrarMensaje } from "./ui.js";

async function cargarTodo() {
    const [desarrolladoras, consolas, generos, juegos, socios, ejemplares] = await Promise.all([
        cargarLista("desarrolladoras", d => `${d.nombre} (${d.pais})`, cargarTodo),
        cargarLista("consolas", c => `${c.nombre} - ${c.año_lanzamiento}`, cargarTodo),
        cargarLista("generos", g => g.nombre, cargarTodo),
        pedir("/juegos"),
        pedir("/socios"),
        pedir("/ejemplares?disponible=true"),
    ]);

    llenarSelect("sel-desarrolladora", desarrolladoras, d => d.nombre, "Desarrolladora");
    llenarSelect("sel-consola", consolas, c => c.nombre, "Consola");
    llenarSelect("sel-genero", generos, g => g.nombre, "Género");
    llenarSelect("sel-consolas", consolas, c => c.nombre);
    llenarSelect("sel-generos", generos, g => g.nombre);
    llenarSugerencias("sugerencias-juegos", juegos.map(j => j.titulo));
    llenarSugerencias("sugerencias-socios", socios.flatMap(s => [s.nombre, s.apellido]));
    llenarSelect("sel-juego", juegos, j => j.titulo, "Juego");
    llenarSelect("sel-socio", socios, s => `${s.apellido}, ${s.nombre}`, "Socio");
    llenarSelect("sel-ejemplar", ejemplares,
        e => `N° ${e.id} - ${e.titulo} (${e.consola})`, "Ejemplar disponible");

    document.querySelector("#ficha").hidden = true;
    document.querySelector("#historial").hidden = true;
    await Promise.all([
        cargarJuegos(cargarTodo),
        cargarEjemplares(cargarTodo),
        cargarSocios(cargarTodo),
        cargarPrestamos(cargarTodo),
    ]);
}

llenarSelect("sel-clasificacion", ["E", "E10+", "T", "M"].map(c => ({ id: c })), c => c.id, "Clasificación");
llenarSelect("sel-estado", ["nuevo", "bueno", "regular", "malo"].map(e => ({ id: e })), e => e.id, "Estado");

for (const boton of document.querySelectorAll("nav button")) {
    boton.addEventListener("click", () => {
        document.querySelectorAll("main section").forEach(s => s.hidden = s.id !== boton.dataset.seccion);
        document.querySelectorAll("nav button").forEach(b => b.classList.toggle("activo", b === boton));
    });
}

const filtros = {
    "filtro-juegos": cargarJuegos,
    "filtro-ejemplares": cargarEjemplares,
    "filtro-socios": cargarSocios,
    "filtro-prestamos": cargarPrestamos,
};
let espera;
for (const [id, cargar] of Object.entries(filtros)) {
    const form = document.querySelector("#" + id);
    form.addEventListener("submit", evento => {
        evento.preventDefault();
        intentar(() => cargar(cargarTodo));
    });
    form.addEventListener("input", () => {
        clearTimeout(espera);
        espera = setTimeout(() => intentar(() => cargar(cargarTodo)), 300);
    });
}

const altas = {
    "nuevo-juego": "/juegos",
    "nuevo-ejemplar": "/ejemplares",
    "nuevo-socio": "/socios",
    "nuevo-prestamo": "/prestamos",
    "nueva-desarrolladora": "/desarrolladoras",
    "nueva-consola": "/consolas",
    "nuevo-genero": "/generos",
};
for (const [id, url] of Object.entries(altas)) {
    document.querySelector("#" + id).addEventListener("submit", evento => {
        evento.preventDefault();
        const form = evento.target;
        intentar(async () => {
            await pedir(url, "POST", leerFormulario(form));
            mostrarMensaje("Guardado");
            form.reset();
            await cargarTodo();
        });
    });
}

intentar(cargarTodo);
