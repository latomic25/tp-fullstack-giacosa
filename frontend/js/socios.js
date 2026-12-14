import { pedir } from "./api.js";
import { botonBorrar, conFiltros, crear, crearBoton, dibujarTabla } from "./ui.js";

let ultimaBusqueda = 0;

export async function cargarSocios(recargar) {
    const numero = ++ultimaBusqueda;
    const socios = await pedir(conFiltros("/socios", "filtro-socios"));
    if (numero !== ultimaBusqueda) return;

    dibujarTabla("tabla-socios", ["Nombre", "Email", "Activo", ""], socios.map(socio => {
        const botones = crear("div");
        botones.appendChild(crearBoton("Historial", () => verHistorial(socio.id)));
        botones.append(" ");
        botones.appendChild(crearBoton(socio.activo ? "Desactivar" : "Activar", async () => {
            await pedir(`/socios/${socio.id}`, "PUT", { ...socio, activo: !socio.activo });
            await recargar();
        }));
        botones.append(" ");
        botones.appendChild(botonBorrar(`/socios/${socio.id}`, recargar));

        return [`${socio.apellido}, ${socio.nombre}`, socio.email, socio.activo ? "Sí" : "No", botones];
    }));
}

async function verHistorial(id) {
    const prestamos = await pedir(`/socios/${id}/prestamos`);
    const caja = document.querySelector("#historial");
    caja.textContent = "";
    caja.appendChild(crear("h3", "Historial"));

    for (const p of prestamos) {
        const linea = crear("p", `${p.juego.titulo} (${p.juego.consola}) - ${p.fecha_prestamo} - `);
        linea.appendChild(crear("span", p.estado, p.estado));
        caja.appendChild(linea);
    }
    if (prestamos.length === 0) caja.appendChild(crear("p", "Sin préstamos"));
    caja.hidden = false;
}
