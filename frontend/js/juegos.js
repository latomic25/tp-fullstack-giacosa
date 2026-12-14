import { pedir } from "./api.js";
import { botonBorrar, conFiltros, crear, crearBoton } from "./ui.js";

let ultimaBusqueda = 0;

export async function cargarJuegos(recargar) {
    const numero = ++ultimaBusqueda;
    const juegos = await pedir(conFiltros("/juegos", "filtro-juegos"));
    if (numero !== ultimaBusqueda) return;
    const lista = document.querySelector("#lista-juegos");
    lista.textContent = "";

    for (const juego of juegos) {
        const tarjeta = crear("div", "", "tarjeta");
        tarjeta.appendChild(crear("h3", juego.titulo));
        tarjeta.appendChild(crear("p", `${juego.año_lanzamiento} · ${juego.clasificacion}`));
        tarjeta.appendChild(crearBoton("Ver ficha", () => verFicha(juego.id)));
        tarjeta.append(" ");
        tarjeta.appendChild(botonBorrar(`/juegos/${juego.id}`, recargar));
        lista.appendChild(tarjeta);
    }
    if (juegos.length === 0) lista.appendChild(crear("p", "No hay juegos con esos filtros"));
}

async function verFicha(id) {
    const juego = await pedir(`/juegos/${id}/ficha`);
    const ficha = document.querySelector("#ficha");
    ficha.textContent = "";

    ficha.appendChild(crear("h3", `${juego.titulo} (${juego.año_lanzamiento})`));
    ficha.appendChild(crear("p", "Desarrolladora: " + juego.desarrolladora.nombre));
    ficha.appendChild(crear("p", "Consolas: " + juego.consolas.map(c => c.nombre).join(", ")));
    ficha.appendChild(crear("p", "Géneros: " + juego.generos.map(g => g.nombre).join(", ")));
    ficha.appendChild(crear("p", "Ejemplares disponibles: " + juego.ejemplares_disponibles));
    ficha.hidden = false;
}
