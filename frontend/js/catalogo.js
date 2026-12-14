import { pedir } from "./api.js";
import { botonBorrar, crear } from "./ui.js";

export async function cargarLista(recurso, texto, recargar) {
    const items = await pedir("/" + recurso);
    const lista = document.querySelector("#lista-" + recurso);
    lista.textContent = "";

    for (const item of items) {
        const renglon = crear("li", texto(item));
        renglon.appendChild(botonBorrar(`/${recurso}/${item.id}`, recargar));
        lista.appendChild(renglon);
    }
    return items;
}
