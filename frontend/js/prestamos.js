import { pedir } from "./api.js";
import { conFiltros, crear, crearBoton, dibujarTabla, mostrarMensaje } from "./ui.js";

export async function cargarPrestamos(recargar) {
    const prestamos = await pedir(conFiltros("/prestamos", "filtro-prestamos"));

    dibujarTabla("tabla-prestamos", ["Socio", "Juego", "Prestado", "Vence", "Estado", ""],
        prestamos.map(p => {
            const boton = p.estado === "devuelto" ? "" : crearBoton("Devolver", async () => {
                await pedir(`/prestamos/${p.id}/devolucion`, "POST");
                mostrarMensaje("Devolución registrada");
                await recargar();
            });
            return [p.socio, `${p.titulo} (N° ${p.ejemplar_id})`, p.fecha_prestamo,
                p.fecha_vencimiento, crear("span", p.estado, p.estado), boton];
        }));
}
