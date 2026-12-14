export async function pedir(url, metodo = "GET", datos = null) {
    const opciones = { method: metodo, headers: { "Content-Type": "application/json" } };
    if (datos) opciones.body = JSON.stringify(datos);

    const respuesta = await fetch(url, opciones);
    if (respuesta.status === 204) return null;

    const json = await respuesta.json();
    if (!respuesta.ok) {
        let error = json.detail;
        if (Array.isArray(error)) error = error.map(e => e.loc[e.loc.length - 1] + ": " + e.msg).join(", ");
        throw new Error(error);
    }
    return json;
}
