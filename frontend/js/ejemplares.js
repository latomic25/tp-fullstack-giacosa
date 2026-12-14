import { pedir } from "./api.js";
import { botonBorrar, conFiltros, dibujarTabla } from "./ui.js";

export async function cargarEjemplares(recargar) {
    const ejemplares = await pedir(conFiltros("/ejemplares", "filtro-ejemplares"));

    dibujarTabla("tabla-ejemplares", ["N°", "Juego", "Consola", "Estado", "Disponible", ""],
        ejemplares.map(e => [
            e.id, e.titulo, e.consola, e.estado, e.disponible ? "Sí" : "No",
            botonBorrar(`/ejemplares/${e.id}`, recargar),
        ]));
}
