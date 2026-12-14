package com.textilesandinos.sigpt.presentacion.seguridad;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import com.textilesandinos.sigpt.entidades.seguridad.Usuario;
import com.textilesandinos.sigpt.entidades.seguridad.MatrizAcceso;
import com.textilesandinos.sigpt.negocio.comun.ReglaNegocioException;
import com.textilesandinos.sigpt.negocio.seguridad.SeguridadAdminLN;
import com.textilesandinos.sigpt.utilesweb.sesion.SesionUsuario;

import jakarta.servlet.http.HttpSession;

/**
 * Administracion del modulo de seguridad: usuarios, perfiles y matriz de
 * accesos (opciones de menu).
 */
@Controller
public class SeguridadAdminController {

    private final SeguridadAdminLN seguridadAdminLN;

    public SeguridadAdminController(SeguridadAdminLN seguridadAdminLN) {
        this.seguridadAdminLN = seguridadAdminLN;
    }

    /** Usuarios del sistema. */
    @GetMapping("/seguridad/usuarios")
    public String usuarios(Model modelo) {
        modelo.addAttribute("usuarios", seguridadAdminLN.listarUsuarios());
        modelo.addAttribute("perfiles", seguridadAdminLN.listarPerfiles());
        modelo.addAttribute("usuario", new Usuario());
        return "seguridad/usuarios";
    }

    /** Carga los datos de un usuario en el formulario de edición. */
    @GetMapping("/seguridad/usuarios/editar")
    public String editarUsuario(@RequestParam int idUsuario, Model modelo,
            RedirectAttributes redireccion) {
        try {
            modelo.addAttribute("usuarios", seguridadAdminLN.listarUsuarios());
            modelo.addAttribute("perfiles", seguridadAdminLN.listarPerfiles());
            modelo.addAttribute("usuario", seguridadAdminLN.buscarUsuario(idUsuario));
            return "seguridad/usuarios";
        } catch (ReglaNegocioException e) {
            redireccion.addFlashAttribute("mensajeError", e.getMessage());
            return "redirect:/seguridad/usuarios";
        }
    }

    /** Registra o actualiza un usuario. */
    @PostMapping("/seguridad/usuarios/guardar")
    public String guardarUsuario(Usuario usuario, @RequestParam(required = false) String clave,
            HttpSession sesion, Model modelo, RedirectAttributes redireccion) {
        try {
            boolean esNuevo = usuario.getIdUsuario() == null;
            if (esNuevo) {
                seguridadAdminLN.registrarUsuario(usuario, clave, usuarioActual(sesion));
                redireccion.addFlashAttribute("mensajeExito",
                        "Usuario registrado satisfactoriamente");
            } else {
                seguridadAdminLN.actualizarUsuario(usuario, usuarioActual(sesion));
                if (clave != null && !clave.isBlank()) {
                    seguridadAdminLN.resetearClave(usuario.getIdUsuario(), usuarioActual(sesion), clave);
                }
                redireccion.addFlashAttribute("mensajeExito", "Usuario actualizado");
            }
            return "redirect:/seguridad/usuarios";
        } catch (ReglaNegocioException e) {
            modelo.addAttribute("mensajeError", e.getMessage());
            modelo.addAttribute("usuarios", seguridadAdminLN.listarUsuarios());
            modelo.addAttribute("perfiles", seguridadAdminLN.listarPerfiles());
            modelo.addAttribute("usuario", usuario);
            return "seguridad/usuarios";
        }
    }

    /** Genera una clave nueva para un usuario. */
    @PostMapping("/seguridad/usuarios/clave")
    public String resetearClave(@RequestParam int idUsuario,
            @RequestParam(required = false) String clave, HttpSession sesion,
            RedirectAttributes redireccion) {
        try {
            seguridadAdminLN.resetearClave(idUsuario, usuarioActual(sesion), clave);
            redireccion.addFlashAttribute("mensajeExito", "Clave actualizada");
        } catch (ReglaNegocioException e) {
            redireccion.addFlashAttribute("mensajeError", e.getMessage());
        }
        return "redirect:/seguridad/usuarios";
    }

    /** Elimina una cuenta después de validar que no sea la sesión actual. */
    @PostMapping("/seguridad/usuarios/eliminar")
    public String eliminarUsuario(@RequestParam int idUsuario, HttpSession sesion,
            RedirectAttributes redireccion) {
        try {
            Usuario actual = SesionUsuario.usuario(sesion);
            seguridadAdminLN.eliminarUsuario(idUsuario,
                    actual == null ? null : actual.getIdUsuario(), usuarioActual(sesion));
            redireccion.addFlashAttribute("mensajeExito", "Usuario eliminado satisfactoriamente");
        } catch (ReglaNegocioException e) {
            redireccion.addFlashAttribute("mensajeError", e.getMessage());
        } catch (RuntimeException e) {
            redireccion.addFlashAttribute("mensajeError",
                    "No se puede eliminar el usuario porque tiene información relacionada.");
        }
        return "redirect:/seguridad/usuarios";
    }

    /** Perfiles del sistema. */
    @GetMapping("/seguridad/perfiles")
    public String perfiles(Model modelo) {
        modelo.addAttribute("perfiles", seguridadAdminLN.listarPerfiles());
        modelo.addAttribute("matriz", compactarMatriz(seguridadAdminLN.listarMatrizAccesos()));
        return "seguridad/perfiles";
    }

    /** Catálogo de opciones del menú. */
    @GetMapping("/seguridad/opciones")
    public String opciones(Model modelo) {
        modelo.addAttribute("opciones", seguridadAdminLN.listarOpciones());
        return "seguridad/opciones";
    }

    private String usuarioActual(HttpSession sesion) {
        var usuario = SesionUsuario.usuario(sesion);
        return usuario == null ? "sistema" : usuario.getCodUsuario();
    }

    /**
     * Convierte la matriz perfil x opción (una fila por combinación) en una fila
     * visual por opción. Los grupos y el login no son permisos accionables, por
     * eso se muestran como encabezados o se excluyen, respectivamente.
     */
    private List<FilaMatrizVista> compactarMatriz(List<MatrizAcceso> matriz) {
        var filas = new LinkedHashMap<Integer, FilaMatrizVista>();
        for (MatrizAcceso acceso : matriz) {
            String ruta = acceso.getUrlOpcion();
            if (ruta == null || ruta.isBlank() || "/seguridad/login".equals(ruta)) {
                continue;
            }
            var fila = filas.computeIfAbsent(acceso.getIdOpcion(), id ->
                    new FilaMatrizVista(grupoDe(ruta), acceso.getNombreOpcion()));
            if (acceso.isAsignado()) {
                fila.asignar(acceso.getIdPerfil());
            }
        }
        return new ArrayList<>(filas.values());
    }

    private String grupoDe(String ruta) {
        if ("/inicio".equals(ruta)) {
            return "General";
        }
        String[] partes = ruta.split("/");
        String grupo = partes.length > 1 ? partes[1] : "general";
        return grupo.substring(0, 1).toUpperCase(Locale.ROOT) + grupo.substring(1);
    }

    /** Fila compacta consumida únicamente por la vista de perfiles. */
    public static final class FilaMatrizVista {
        private final String grupo;
        private final String nombreOpcion;
        private final Set<Integer> perfiles = new LinkedHashSet<>();

        public FilaMatrizVista(String grupo, String nombreOpcion) {
            this.grupo = grupo;
            this.nombreOpcion = nombreOpcion;
        }

        public String getGrupo() {
            return grupo;
        }

        public String getNombreOpcion() {
            return nombreOpcion;
        }

        public boolean asignadoA(Integer idPerfil) {
            return perfiles.contains(idPerfil);
        }

        public void asignar(Integer idPerfil) {
            perfiles.add(idPerfil);
        }
    }
}
