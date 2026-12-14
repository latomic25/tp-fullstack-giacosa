import { pedir } from "./api.js";

let temporizador;
export function mostrarMensaje(texto, esError = false) {
    const mensaje = document.querySelector("#mensaje");
    mensaje.textContent = texto;
    mensaje.className = esError ? "error" : "";
    mensaje.hidden = false;
    clearTimeout(temporizador);
    temporizador = setTimeout(() => mensaje.hidden = true, 4000);
}

export async function intentar(accion) {
    try {
        await accion();
    } catch (error) {
        mostrarMensaje(error.message, true);
    }
}

export function crear(etiqueta, texto = "", clase = "") {
    const elemento = document.createElement(etiqueta);
    elemento.textContent = texto;
    if (clase) elemento.className = clase;
    return elemento;
}

export function crearBoton(texto, alHacerClic, clase = "") {
    const boton = crear("button", texto, clase);
    boton.type = "button";
    boton.addEventListener("click", () => intentar(alHacerClic));
    return boton;
}

export function botonBorrar(url, recargar) {
    return crearBoton("Borrar", async () => {
        if (!confirm("¿Seguro que querés eliminarlo?")) return;
        await pedir(url, "DELETE");
        mostrarMensaje("Eliminado");
        await recargar();
    }, "peligro");
}

export function dibujarTabla(id, titulos, filas) {
    const tabla = document.querySelector("#" + id);
    tabla.textContent = "";

    const encabezado = crear("tr");
    for (const titulo of titulos) encabezado.appendChild(crear("th", titulo));
    tabla.appendChild(encabezado);

    for (const celdas of filas) {
        const fila = crear("tr");
        for (const celda of celdas) {
            const td = crear("td");
            td.append(celda);
            fila.appendChild(td);
        }
        tabla.appendChild(fila);
    }
}

export function llenarSelect(clase, lista, texto, primera) {
    for (const select of document.querySelectorAll("." + clase)) {
        const elegido = select.value;
        select.textContent = "";
        if (primera) {
            const opcion = crear("option", primera);
            opcion.value = "";
            select.appendChild(opcion);
        }
        for (const item of lista) {
            const opcion = crear("option", texto(item));
            opcion.value = item.id;
            select.appendChild(opcion);
        }
        if (!select.multiple && elegido) select.value = elegido;
    }
}

export function llenarSugerencias(id, textos) {
    const lista = document.querySelector("#" + id);
    lista.textContent = "";
    for (const texto of new Set(textos)) {
        const opcion = crear("option");
        opcion.value = texto;
        lista.appendChild(opcion);
    }
}

export function leerFormulario(form) {
    const datos = {};
    for (const campo of form.elements) {
        if (!campo.name) continue;
        if (campo.multiple) {
            datos[campo.name] = [...campo.selectedOptions].map(o => Number(o.value));
        } else if (campo.value !== "") {
            datos[campo.name] = campo.value;
        }
    }
    return datos;
}

export function conFiltros(url, idFormulario) {
    const form = document.querySelector("#" + idFormulario);
    return url + "?" + new URLSearchParams(leerFormulario(form));
}
