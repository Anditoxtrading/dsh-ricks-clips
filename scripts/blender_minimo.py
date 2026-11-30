import bpy
import bmesh
import json
import math
import os
import sys
from mathutils import Vector, Euler

# ==============================================================================
# CONFIGURACIÓN GLOBAL Y CARGA DE TIEMPOS (words.json o demo 15.0 s)
# ==============================================================================
FPS = 30
RES_X = 608
RES_Y = 1080

# Hitos temporales por defecto (3.2 pal/s -> 48 palabras = 15.0 s)
DEFAULT_TIMING = {
    "duration": 15.0,
    "scene1_end": 5.6,    # Fin aula ("...y su clase se rio.")
    "whip_end": 6.0,      # Whip-move de 0.4 s hacia el congelador
    "rival_put": 7.6,     # Rival mete vaso 35°C
    "erasto_put": 9.3,    # Erasto mete vaso 100°C
    "freeze_win": 11.2,   # Vaso de Erasto cristaliza primero ("...ganó por minutos.")
    "reveal_start": 11.2, # "Verás, la evaporación..." (sin marca de luz)
}


def load_timing(words_path="words.json"):
    timing = DEFAULT_TIMING.copy()
    if not os.path.exists(words_path):
        return timing

    with open(words_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    words = data if isinstance(data, list) else data.get("words", [])
    if not words:
        return timing

    total_dur = max(float(words[-1]["end"]), 4.0)
    scale = total_dur / DEFAULT_TIMING["duration"]
    for k, v in timing.items():
        timing[k] = round(v * scale, 3)

    # Ajustar hitos exactos buscando palabras clave si existen en words.json
    for w in words:
        txt = w["word"].lower().strip(".,;:!?¡¿")
        if txt == "rio":
            timing["scene1_end"] = float(w["end"])
            timing["whip_end"] = round(timing["scene1_end"] + 0.4, 3)
        elif txt == "minutos":
            timing["freeze_win"] = float(w["end"])
        elif txt == "verás":
            timing["reveal_start"] = float(w["start"])

    timing["duration"] = total_dur
    return timing


def f_at(sec):
    return max(1, int(round(sec * FPS)))


# ==============================================================================
# UTILIDADES DE LIMPIEZA, MATERIALES Y CURVAS BEZIER (Compatibles Blender 3.6 - 5.x)
# ==============================================================================
def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_or_create_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    if parent is None:
        bpy.context.scene.collection.children.link(col)
    else:
        parent.children.link(col)
    return col


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def make_principled_mat(name, base_color, roughness=0.65, emission_color=None, emission_strength=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*base_color[:3], 1.0)
    bsdf.inputs["Roughness"].default_value = roughness

    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.25
    elif "Specular" in bsdf.inputs:
        bsdf.inputs["Specular"].default_value = 0.25

    if emission_color and emission_strength > 0:
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*emission_color[:3], 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
        elif "Emission" in bsdf.inputs:
            bsdf.inputs["Emission"].default_value = (*emission_color[:3], 1.0)

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_head_cell_shader(name="Mat_Cabeza_Cell"):
    """
    §3.3 y §3.4: Cabeza blanca con cell shading en un solo lado y highlight en el borde.
    Diffuse BSDF -> Shader to RGB -> ColorRamp -> Output.
    """
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    s2rgb = nt.nodes.new("ShaderNodeShaderToRGB")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    diff.inputs["Roughness"].default_value = 0.9

    # 3 bandas: sombra suave en el lado opuesto (nunca gris oscuro), blanco puro base, highlight
    cr = ramp.color_ramp
    cr.interpolation = "EASE"
    cr.elements[0].position = 0.04
    cr.elements[0].color = (0.76, 0.80, 0.86, 1.0)  # Sombra definida en un lado
    cr.elements[1].position = 0.32
    cr.elements[1].color = (1.0, 1.0, 1.0, 1.0)     # Blanco puro base
    hi = cr.elements.new(0.86)
    hi.color = (1.0, 1.0, 1.0, 1.0)                 # Highlight fino

    nt.links.new(diff.outputs["BSDF"], s2rgb.inputs["Shader"])
    nt.links.new(s2rgb.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], out.inputs["Surface"])
    return mat


def set_all_bezier(id_data):
    """Fuerza interpolación BEZIER con asas AUTO_CLAMPED en todos los keyframes."""
    if not id_data or not id_data.animation_data or not id_data.animation_data.action:
        return
    action = id_data.animation_data.action
    fcurves = []
    if hasattr(action, "fcurves"):
        fcurves = list(action.fcurves)
    elif hasattr(action, "layers"):
        for layer in action.layers:
            for strip in layer.strips:
                if hasattr(strip, "channelbags"):
                    for cb in strip.channelbags:
                        fcurves.extend(cb.fcurves)

    for fc in fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"


def add_box(name, size, loc, mat, col, rot=(0, 0, 0), parent=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)

    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()

    obj.location = loc
    obj.rotation_euler = rot
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_cylinder(name, radius, depth, loc, mat, col, rot=(0, 0, 0), segments=24, parent=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)

    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segments,
        radius1=radius,
        radius2=radius,
        depth=depth,
    )
    bm.to_mesh(mesh)
    bm.free()

    obj.location = loc
    obj.rotation_euler = rot
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_sphere(name, radius, loc, mat, col, segments=24, rings=16, parent=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)

    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings, radius=radius)
    bm.to_mesh(mesh)
    bm.free()

    for p in mesh.polygons:
        p.use_smooth = True

    obj.location = loc
    obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


# ==============================================================================
# §4. CONSTRUCCIÓN DEL MUNDO 3D PARTE POR PARTE (buildWorld)
# ==============================================================================
def buildWorld(timing):
    col_world = get_or_create_collection("World_3D")

    # Paleta saturación moderada (~0.44)
    m_floor = make_principled_mat("M_SueloMadera", (0.42, 0.31, 0.21), roughness=0.55)
    m_wall = make_principled_mat("M_ParedAula", (0.76, 0.74, 0.68), roughness=0.85)
    m_board = make_principled_mat("M_Pizarra", (0.14, 0.26, 0.19), roughness=0.70)
    m_wood = make_principled_mat("M_MaderaPupitre", (0.52, 0.36, 0.22), roughness=0.55)
    m_metal = make_principled_mat("M_Metal", (0.28, 0.30, 0.33), roughness=0.40)
    m_glass = make_principled_mat("M_Vaso", (0.78, 0.86, 0.90), roughness=0.15)
    m_hot = make_principled_mat("M_AguaCaliente", (0.85, 0.42, 0.32), roughness=0.25)
    m_warm = make_principled_mat("M_AguaTibia", (0.35, 0.58, 0.82), roughness=0.25)
    m_ice = make_principled_mat("M_Hielo", (0.82, 0.94, 1.0), roughness=0.12, emission_color=(0.75, 0.92, 1.0), emission_strength=0.35)
    m_steam = make_principled_mat("M_Vapor", (0.95, 0.96, 0.98), roughness=0.9, emission_color=(1.0, 1.0, 1.0), emission_strength=0.25)
    m_fridge_ext = make_principled_mat("M_CongeladorExt", (0.78, 0.81, 0.84), roughness=0.35)
    m_fridge_in = make_principled_mat("M_CongeladorInt", (0.62, 0.76, 0.88), roughness=0.40)
    m_fridge_glow = make_principled_mat("M_LuzCongelador", (0.75, 0.92, 1.0), roughness=0.1, emission_color=(0.75, 0.92, 1.0), emission_strength=6.0)
    m_kitchen_wall = make_principled_mat("M_ParedCocina", (0.36, 0.41, 0.48), roughness=0.75)

    # --------------------------------------------------------------------------
    # ESCENARIO 1: AULA DE FÍSICA (x in [-3.2, 3.2], y in [-3.0, 3.0])
    # --------------------------------------------------------------------------
    add_box("Aula_Suelo", (6.4, 6.0, 0.1), (0.0, 0.0, -0.05), m_floor, col_world)
    add_box("Aula_Techo", (6.4, 6.0, 0.1), (0.0, 0.0, 3.25), m_wall, col_world)
    add_box("Aula_ParedFondo", (6.4, 0.15, 3.2), (0.0, 2.8, 1.6), m_wall, col_world)
    add_box("Aula_ParedDerecha", (0.15, 6.0, 3.2), (3.1, 0.0, 1.6), m_wall, col_world)

    # Pared izquierda con hueco real de ventana (para que el Sol entre y proyecte sombras)
    add_box("Aula_ParedIzq_Inf", (0.18, 6.0, 0.95), (-3.1, 0.0, 0.475), m_wall, col_world)
    add_box("Aula_ParedIzq_Sup", (0.18, 6.0, 0.85), (-3.1, 0.0, 2.775), m_wall, col_world)
    add_box("Aula_ParedIzq_Norte", (0.18, 2.1, 1.4), (-3.1, 1.95, 1.65), m_wall, col_world)
    add_box("Aula_ParedIzq_Sur", (0.18, 2.1, 1.4), (-3.1, -1.95, 1.65), m_wall, col_world)
    # Marco y travesaño de la ventana
    add_box("Ventana_MarcoVert", (0.22, 0.06, 1.4), (-3.1, 0.0, 1.65), m_wood, col_world)
    add_box("Ventana_MarcoHoriz", (0.22, 1.8, 0.06), (-3.1, 0.0, 1.65), m_wood, col_world)

    # Pizarra al fondo con marco y tiza
    add_box("Pizarra_Tablero", (2.6, 0.05, 1.15), (0.1, 2.68, 1.55), m_board, col_world)
    add_box("Pizarra_Repisa", (2.65, 0.12, 0.04), (0.1, 2.64, 0.96), m_wood, col_world)

    # Estantería con libros de colores
    add_box("Estanteria_Cuerpo", (0.4, 1.1, 1.8), (2.75, 1.8, 0.9), m_wood, col_world)
    book_colors = [(0.72, 0.25, 0.22), (0.24, 0.45, 0.68), (0.78, 0.62, 0.24), (0.28, 0.55, 0.36)]
    for i, bc in enumerate(book_colors):
        m_bk = make_principled_mat(f"M_Libro_{i}", bc, roughness=0.6)
        add_box(f"Libro_{i}", (0.24, 0.08, 0.26), (2.70, 1.45 + i * 0.18, 1.38), m_bk, col_world)

    # Pupitres (uno en primer plano para el experimento, dos al fondo)
    desk_positions = [(-0.25, -0.62, 0.0), (-1.45, 1.1, 0.0), (1.15, 1.1, 0.0)]
    for idx, (dx, dy, dz) in enumerate(desk_positions):
        add_box(f"Pupitre_Tapa_{idx}", (0.95, 0.55, 0.04), (dx, dy, 0.74), m_wood, col_world)
        for lx in (-0.42, 0.42):
            for ly in (-0.22, 0.22):
                add_cylinder(f"Pupitre_Pata_{idx}_{lx}_{ly}", 0.02, 0.72, (dx + lx, dy + ly, 0.36), m_metal, col_world)

    # Vaso de experimento en el aula (pista visual 100°C + vapor animado)
    add_cylinder("Aula_Vaso", 0.065, 0.16, (-0.18, -0.58, 0.84), m_glass, col_world)
    add_cylinder("Aula_Liquido100", 0.058, 0.12, (-0.18, -0.58, 0.82), m_hot, col_world)

    # Objeto animado en Escena 1: partículas de vapor subiendo y motas de polvo en el haz solar
    for s_idx in range(4):
        puff = add_sphere(f"Aula_Vapor_{s_idx}", 0.028, (-0.18, -0.58, 0.94), m_steam, col_world, segments=12, rings=8)
        offset = s_idx * 14
        for step in range(0, f_at(timing["scene1_end"]) + 20, 28):
            f_start = max(1, step - offset)
            f_end = f_start + 26
            puff.location = (-0.18 + 0.015 * math.sin(s_idx), -0.58, 0.94)
            puff.scale = (0.5, 0.5, 0.5)
            puff.keyframe_insert("location", frame=f_start)
            puff.keyframe_insert("scale", frame=f_start)

            puff.location = (-0.15 - 0.015 * math.sin(s_idx), -0.56, 1.24)
            puff.scale = (1.35, 1.35, 1.35)
            puff.keyframe_insert("location", frame=f_end)
            puff.keyframe_insert("scale", frame=f_end)
        set_all_bezier(puff)

    # --------------------------------------------------------------------------
    # ESCENARIO 2 Y 3: COCINA Y CONGELADOR 3D ABIERTO (x in [5.5, 11.5])
    # --------------------------------------------------------------------------
    add_box("Cocina_Suelo", (6.0, 6.0, 0.1), (8.5, 0.0, -0.05), m_floor, col_world)
    add_box("Cocina_Techo", (6.0, 6.0, 0.1), (8.5, 0.0, 3.25), m_kitchen_wall, col_world)
    add_box("Cocina_ParedIzq", (0.15, 6.0, 3.2), (5.6, 0.0, 1.6), m_kitchen_wall, col_world)
    add_box("Cocina_ParedDer", (0.15, 6.0, 3.2), (11.4, 0.0, 1.6), m_kitchen_wall, col_world)
    add_box("Cocina_ParedSur", (6.0, 0.15, 3.2), (8.5, -2.8, 1.6), m_kitchen_wall, col_world)

    # Mueble/Congelador vertical en (8.5, 1.15): interior hueco real para POV de cámara
    # Base, laterales, techo y estante interior (la trasera queda abierta para la lente POV)
    add_box("Congelador_Base", (1.10, 0.75, 0.88), (8.5, 1.15, 0.44), m_fridge_ext, col_world)
    add_box("Congelador_Estante", (0.98, 0.68, 0.04), (8.5, 1.15, 0.90), m_fridge_in, col_world)
    add_box("Congelador_LatIzq", (0.07, 0.75, 0.85), (7.98, 1.15, 1.30), m_fridge_ext, col_world)
    add_box("Congelador_LatDer", (0.07, 0.75, 0.85), (9.02, 1.15, 1.30), m_fridge_ext, col_world)
    add_box("Congelador_Techo", (1.10, 0.75, 0.08), (8.5, 1.15, 1.72), m_fridge_ext, col_world)

    # Barra de luz práctica visible dentro del congelador (§3.8)
    add_box("Congelador_TuboLuz", (0.76, 0.05, 0.03), (8.5, 1.05, 1.64), m_fridge_glow, col_world)

    # Puerta articulada del congelador (pivote en x=7.98, y=0.78)
    door_pivot = bpy.data.objects.new("Congelador_Bisagra", None)
    link_obj(door_pivot, col_world)
    door_pivot.location = (7.98, 0.78, 1.30)
    add_box("Congelador_Puerta", (1.06, 0.06, 0.84), (0.53, 0.0, 0.0), m_fridge_ext, col_world, parent=door_pivot)

    # Animación de la puerta abriéndose durante el whip-move
    door_pivot.rotation_euler = (0.0, 0.0, 0.0)
    door_pivot.keyframe_insert("rotation_euler", frame=f_at(timing["scene1_end"]))
    door_pivot.rotation_euler = (0.0, 0.0, math.radians(-108.0))
    door_pivot.keyframe_insert("rotation_euler", frame=f_at(timing["whip_end"] + 0.35))
    set_all_bezier(door_pivot)

    # Vaso del Rival (35°C, izquierda desde POV interior -> x=8.68) y Vaso de Erasto (100°C, x=8.32)
    # Ambos aparecen entrando desde las manos al estante de forma continua (sin popping)
    vaso_rival = add_cylinder("Vaso_Rival_35C", 0.062, 0.15, (8.68, 0.45, 1.05), m_glass, col_world)
    add_cylinder("Liq_Rival_35C", 0.055, 0.115, (0.0, 0.0, -0.01), m_warm, col_world, parent=vaso_rival)

    vaso_rival.location = (8.68, 0.25, 1.12)
    vaso_rival.keyframe_insert("location", frame=f_at(timing["whip_end"]))
    vaso_rival.location = (8.68, 0.96, 0.995)
    vaso_rival.keyframe_insert("location", frame=f_at(timing["rival_put"]))
    set_all_bezier(vaso_rival)

    vaso_erasto = add_cylinder("Vaso_Erasto_100C", 0.062, 0.15, (8.32, 0.45, 1.05), m_glass, col_world)
    # Nivel ligeramente menor por evaporación (pista visual de la explicación)
    add_cylinder("Liq_Erasto_100C", 0.055, 0.098, (0.0, 0.0, -0.018), m_hot, col_world, parent=vaso_erasto)
    # Bloque de hielo/escarcha que crece suavemente en el vaso de Erasto antes que en el del rival
    hielo_erasto = add_cylinder("Hielo_Erasto", 0.057, 0.105, (0.0, 0.0, -0.014), m_ice, col_world, parent=vaso_erasto)

    vaso_erasto.location = (8.32, 0.20, 1.14)
    vaso_erasto.keyframe_insert("location", frame=f_at(timing["rival_put"]))
    vaso_erasto.location = (8.32, 0.96, 0.995)
    vaso_erasto.keyframe_insert("location", frame=f_at(timing["erasto_put"]))
    set_all_bezier(vaso_erasto)

    # Crecimiento progresivo del hielo (sin popping en 1 fotograma)
    hielo_erasto.scale = (0.01, 0.01, 0.01)
    hielo_erasto.keyframe_insert("scale", frame=f_at(timing["erasto_put"] + 0.2))
    hielo_erasto.scale = (1.02, 1.02, 1.02)
    hielo_erasto.keyframe_insert("scale", frame=f_at(timing["freeze_win"]))
    set_all_bezier(hielo_erasto)


# ==============================================================================
# §2b Y §4. PERSONAJE PALITO 3D CON ESQUELETO REAL, ROPA 3D Y CARA MULTI-FRAME
# ==============================================================================
class StickCharacter:
    def __init__(self, name, shirt_color, pants_color, location, yaw_deg=0.0):
        self.name = name
        self.col = get_or_create_collection(f"Char_{name}")

        # Dimensiones anatómicas para IK exacta de pies plantados
        self.hip_height = 0.78
        self.thigh_len = 0.40
        self.shin_len = 0.38
        self.foot_sole_z = 0.03
        self.hip_spread_x = 0.11

        # Materiales
        self.m_head = make_head_cell_shader()
        self.m_shirt = make_principled_mat(f"M_Camisa_{name}", shirt_color, roughness=0.62)
        self.m_stripe = make_principled_mat(
            f"M_DetalleCamisa_{name}",
            (min(1.0, shirt_color[0] + 0.25), min(1.0, shirt_color[1] + 0.25), min(1.0, shirt_color[2] + 0.25)),
            roughness=0.55,
        )
        self.m_pants = make_principled_mat(f"M_Pantalon_{name}", pants_color, roughness=0.72)
        self.m_limb = make_principled_mat("M_Miembros", (0.10, 0.10, 0.12), roughness=0.5)
        self.m_face = make_principled_mat("M_RasgosCara", (0.06, 0.06, 0.08), roughness=0.4)

        # Crear Armature real
        arm_data = bpy.data.armatures.new(f"{name}_ArmatureData")
        self.arm = bpy.data.objects.new(f"{name}_Rig", arm_data)
        link_obj(self.arm, self.col)
        self.arm.location = location
        self.arm.rotation_euler = (0.0, 0.0, math.radians(yaw_deg))

        bpy.context.view_layer.objects.active = self.arm
        bpy.ops.object.mode_set(mode="EDIT")
        eb = arm_data.edit_bones

        def new_bone(bname, head, tail, parent=None, connect=False):
            b = eb.new(bname)
            b.head = Vector(head)
            b.tail = Vector(tail)
            if parent:
                b.parent = parent
                b.use_connect = connect
            return b

        pelvis = new_bone("pelvis", (0, 0, self.hip_height), (0, 0, self.hip_height + 0.12))
        chest = new_bone("chest", (0, 0, self.hip_height + 0.12), (0, 0, self.hip_height + 0.44), pelvis, True)
        head = new_bone("head", (0, 0, self.hip_height + 0.46), (0, 0, self.hip_height + 0.88), chest, False)

        # Brazos
        sh_z = self.hip_height + 0.40
        ua_l = new_bone("upper_arm.L", (-0.16, 0, sh_z), (-0.16, 0, sh_z - 0.26), chest, False)
        fa_l = new_bone("forearm.L", (-0.16, 0, sh_z - 0.26), (-0.16, 0, sh_z - 0.50), ua_l, True)

        ua_r = new_bone("upper_arm.R", (0.16, 0, sh_z), (0.16, 0, sh_z - 0.26), chest, False)
        fa_r = new_bone("forearm.R", (0.16, 0, sh_z - 0.26), (0.16, 0, sh_z - 0.50), ua_r, True)

        # Piernas (L = izquierda -X, R = derecha +X)
        th_l = new_bone("thigh.L", (-self.hip_spread_x, 0, self.hip_height), (-self.hip_spread_x, 0, self.hip_height - self.thigh_len), pelvis, False)
        sh_l = new_bone("shin.L", (-self.hip_spread_x, 0, self.hip_height - self.thigh_len), (-self.hip_spread_x, 0, self.foot_sole_z), th_l, True)
        ft_l = new_bone("foot.L", (-self.hip_spread_x, 0, self.foot_sole_z), (-self.hip_spread_x, -0.14, self.foot_sole_z), sh_l, True)

        th_r = new_bone("thigh.R", (self.hip_spread_x, 0, self.hip_height), (self.hip_spread_x, 0, self.hip_height - self.thigh_len), pelvis, False)
        sh_r = new_bone("shin.R", (self.hip_spread_x, 0, self.hip_height - self.thigh_len), (self.hip_spread_x, 0, self.foot_sole_z), th_r, True)
        ft_r = new_bone("foot.R", (self.hip_spread_x, 0, self.foot_sole_z), (self.hip_spread_x, -0.14, self.foot_sole_z), sh_r, True)

        bpy.ops.object.mode_set(mode="OBJECT")
        for pb in self.arm.pose.bones:
            pb.rotation_mode = "XYZ"

        self._build_meshes()

    def _attach_to_bone(self, obj, bone_name):
        obj.parent = self.arm
        obj.parent_type = "BONE"
        obj.parent_bone = bone_name
        # Compensar offset de cola del hueso en Blender
        bone_len = self.arm.data.bones[bone_name].length
        obj.location.y -= bone_len

    def _build_meshes(self):
        # Torso 3D envolvente con franja y botones reales (se comprimen al girar §3.5)
        torso = add_cylinder(f"{self.name}_Torso", 0.135, 0.34, (0, 0.17, 0), self.m_shirt, self.col, rot=(math.radians(90), 0, 0), segments=24)
        self._attach_to_bone(torso, "chest")

        stripe = add_cylinder(f"{self.name}_Franja", 0.138, 0.055, (0, 0.19, 0), self.m_stripe, self.col, rot=(math.radians(90), 0, 0), segments=24)
        self._attach_to_bone(stripe, "chest")

        for idx, bz in enumerate((0.11, 0.19, 0.27)):
            btn = add_sphere(f"{self.name}_Boton_{idx}", 0.013, (0, bz, -0.138), self.m_stripe, self.col, segments=10, rings=8)
            self._attach_to_bone(btn, "chest")

        # Cadera / Pantalón
        hips = add_cylinder(f"{self.name}_Cadera", 0.13, 0.14, (0, 0.06, 0), self.m_pants, self.col, rot=(math.radians(90), 0, 0), segments=20)
        self._attach_to_bone(hips, "pelvis")

        # Cabeza blanca con cell shading (§3.3)
        head_mesh = add_sphere(f"{self.name}_Cabeza", 0.215, (0, 0.22, 0), self.m_head, self.col, segments=32, rings=24)
        self._attach_to_bone(head_mesh, "head")

        # Rasgos faciales 3D independientes para transiciones cejas -> parpadeo -> boca
        # En coordenadas locales de hueso 'head': +Y es arriba, -Z es el frente de la cara
        self.eye_l = add_sphere(f"{self.name}_OjoL", 0.022, (-0.068, 0.23, -0.205), self.m_face, self.col, segments=12, rings=10)
        self.eye_r = add_sphere(f"{self.name}_OjoR", 0.022, (0.068, 0.23, -0.205), self.m_face, self.col, segments=12, rings=10)
        self.brow_l = add_box(f"{self.name}_CejaL", (0.065, 0.014, 0.014), (-0.068, 0.275, -0.202), self.m_face, self.col)
        self.brow_r = add_box(f"{self.name}_CejaR", (0.065, 0.014, 0.014), (0.068, 0.275, -0.202), self.m_face, self.col)
        self.mouth = add_box(f"{self.name}_Boca", (0.085, 0.016, 0.016), (0.0, 0.145, -0.204), self.m_face, self.col)

        for feat in (self.eye_l, self.eye_r, self.brow_l, self.brow_r, self.mouth):
            self._attach_to_bone(feat, "head")

        # Extremidades finas articuladas
        for side in ("L", "R"):
            ua = add_cylinder(f"{self.name}_Brazo_{side}", 0.024, 0.26, (0, 0.13, 0), self.m_limb, self.col, rot=(math.radians(90), 0, 0), segments=14)
            self._attach_to_bone(ua, f"upper_arm.{side}")

            fa = add_cylinder(f"{self.name}_Antebrazo_{side}", 0.021, 0.24, (0, 0.12, 0), self.m_limb, self.col, rot=(math.radians(90), 0, 0), segments=14)
            self._attach_to_bone(fa, f"forearm.{side}")

            hand = add_sphere(f"{self.name}_Mano_{side}", 0.032, (0, 0.24, 0), self.m_head, self.col, segments=12, rings=10)
            self._attach_to_bone(hand, f"forearm.{side}")

            th = add_cylinder(f"{self.name}_Muslo_{side}", 0.030, self.thigh_len, (0, self.thigh_len * 0.5, 0), self.m_pants, self.col, rot=(math.radians(90), 0, 0), segments=14)
            self._attach_to_bone(th, f"thigh.{side}")

            sh = add_cylinder(f"{self.name}_Pierna_{side}", 0.025, self.shin_len, (0, self.shin_len * 0.5, 0), self.m_limb, self.col, rot=(math.radians(90), 0, 0), segments=14)
            self._attach_to_bone(sh, f"shin.{side}")

            ft = add_box(f"{self.name}_Pie_{side}", (0.065, 0.15, 0.042), (0, 0.065, 0.008), self.m_limb, self.col)
            self._attach_to_bone(ft, f"foot.{side}")

    def set_expression(self, frame, emotion):
        """
        §2b: Cambio de expresión en varios fotogramas:
        1) Cejas primero (frame - 4)
        2) Parpadeo + pequeño rebote de cabeza escondiendo el cambio de ojos (frame - 2 a frame + 2)
        3) Boca después (frame + 2)
        """
        presets = {
            "neutral": {"brow_rot": 0.0, "brow_y": 0.0, "eye_s": (1.0, 1.0, 1.0), "mouth_s": (1.0, 1.0, 1.0), "mouth_y": 0.0},
            "feliz": {"brow_rot": -10.0, "brow_y": 0.012, "eye_s": (1.05, 0.85, 1.0), "mouth_s": (1.35, 1.8, 1.0), "mouth_y": 0.006},
            "triste": {"brow_rot": 18.0, "brow_y": -0.010, "eye_s": (0.95, 0.80, 1.0), "mouth_s": (0.85, 0.9, 1.0), "mouth_y": -0.012},
            "sonrisa_dientes": {"brow_rot": -14.0, "brow_y": 0.015, "eye_s": (1.10, 0.78, 1.0), "mouth_s": (1.55, 2.3, 1.0), "mouth_y": 0.008},
        }
        p = presets.get(emotion, presets["neutral"])
        f_brow = max(1, frame - 4)
        f_blink_start = max(1, frame - 2)
        f_blink_mid = max(1, frame)
        f_mouth = frame + 2

        # 1. Cejas primero
        for side, feat in ((-1, self.brow_l), (1, self.brow_r)):
            feat.rotation_euler = (0.0, 0.0, math.radians(side * p["brow_rot"]))
            feat.keyframe_insert("rotation_euler", frame=f_brow)

        # 2. Parpadeo en los ojos + rebote sutil en hueso cabeza
        for eye in (self.eye_l, self.eye_r):
            eye.keyframe_insert("scale", frame=f_blink_start)
            eye.scale = (p["eye_s"][0], 0.06, p["eye_s"][2])
            eye.keyframe_insert("scale", frame=f_blink_mid)
            eye.scale = p["eye_s"]
            eye.keyframe_insert("scale", frame=f_mouth)

        pb_head = self.arm.pose.bones["head"]
        cur_rx = pb_head.rotation_euler.x
        pb_head.rotation_euler.x = cur_rx + math.radians(3.5)
        pb_head.keyframe_insert("rotation_euler", frame=f_blink_mid)
        pb_head.rotation_euler.x = cur_rx
        pb_head.keyframe_insert("rotation_euler", frame=f_mouth)

        # 3. Boca después
        self.mouth.scale = p["mouth_s"]
        self.mouth.keyframe_insert("scale", frame=f_mouth)

    def pose(
        self,
        frame,
        hip_sway=0.0,
        crouch=0.0,
        chest_yaw=0.0,
        chest_pitch=0.0,
        head_yaw=0.0,
        head_pitch=0.0,
        active_arm="R",
        arm_pitch=0.0,
        arm_roll=0.0,
        elbow_pitch=0.0,
    ):
        """
        Posado con peso realista y pies matemáticamente anclados al suelo (z=0.03).
        Solo un brazo anima la acción; el resto acompaña.
        """
        pb = self.arm.pose.bones

        # Pelvis: desplazamiento de peso entre pies + ligera flexión de rodillas
        pb["pelvis"].location = (hip_sway, 0.0, -crouch)
        pb["pelvis"].rotation_euler = (0.0, math.radians(-hip_sway * 45.0), math.radians(chest_yaw * 0.35))
        pb["pelvis"].keyframe_insert("location", frame=frame)
        pb["pelvis"].keyframe_insert("rotation_euler", frame=frame)

        # IK analítica de 2 huesos por pierna para que los pies NO deslicen jamás
        for side, sign in (("L", -1.0), ("R", 1.0)):
            hip_x = sign * self.hip_spread_x + hip_sway
            hip_z = self.hip_height - crouch
            foot_x = sign * self.hip_spread_x
            foot_z = self.foot_sole_z

            dx = foot_x - hip_x
            dz = hip_z - foot_z
            d = min(max(math.hypot(dx, dz), 0.10), self.thigh_len + self.shin_len - 0.004)

            # Ángulos de flexión hacia adelante (+X en local de hueso pierna)
            cos_knee = (self.thigh_len**2 + self.shin_len**2 - d**2) / (2 * self.thigh_len * self.shin_len)
            knee_bend = math.pi - math.acos(max(-1.0, min(1.0, cos_knee)))

            cos_hip = (self.thigh_len**2 + d**2 - self.shin_len**2) / (2 * self.thigh_len * d)
            hip_forward = math.acos(max(-1.0, min(1.0, cos_hip)))
            side_tilt = math.atan2(dx, dz)

            pb[f"thigh.{side}"].rotation_euler = (hip_forward, 0.0, side_tilt)
            pb[f"shin.{side}"].rotation_euler = (-knee_bend, 0.0, 0.0)
            pb[f"foot.{side}"].rotation_euler = (-(hip_forward - knee_bend), 0.0, -side_tilt)

            pb[f"thigh.{side}"].keyframe_insert("rotation_euler", frame=frame)
            pb[f"shin.{side}"].keyframe_insert("rotation_euler", frame=frame)
            pb[f"foot.{side}"].keyframe_insert("rotation_euler", frame=frame)

        # Pecho y cabeza acompañan la acción
        pb["chest"].rotation_euler = (math.radians(chest_pitch), 0.0, math.radians(chest_yaw))
        pb["chest"].keyframe_insert("rotation_euler", frame=frame)

        pb["head"].rotation_euler = (math.radians(head_pitch), 0.0, math.radians(head_yaw))
        pb["head"].keyframe_insert("rotation_euler", frame=frame)

        # Un solo brazo anima la acción; el brazo pasivo descansa con leve balanceo natural
        passive_arm = "L" if active_arm == "R" else "R"
        pb[f"upper_arm.{active_arm}"].rotation_euler = (math.radians(arm_pitch), math.radians(arm_roll), 0.0)
        pb[f"forearm.{active_arm}"].rotation_euler = (math.radians(elbow_pitch), 0.0, 0.0)

        pb[f"upper_arm.{passive_arm}"].rotation_euler = (math.radians(-chest_pitch * 0.4), 0.0, 0.0)
        pb[f"forearm.{passive_arm}"].rotation_euler = (math.radians(12.0), 0.0, 0.0)

        for s in ("L", "R"):
            pb[f"upper_arm.{s}"].keyframe_insert("rotation_euler", frame=frame)
            pb[f"forearm.{s}"].keyframe_insert("rotation_euler", frame=frame)

    def finalize_curves(self):
        set_all_bezier(self.arm)
        for obj in (self.eye_l, self.eye_r, self.brow_l, self.brow_r, self.mouth):
            set_all_bezier(obj)


# ==============================================================================
# §3. ILUMINACIÓN MOTIVADA POR PLANO (Nunca luz plana sin dirección)
# ==============================================================================
def setup_lighting(timing):
    col_lights = get_or_create_collection("Lighting")

    # Ambiente base oscuro-suave: la luz viene de fuentes motivadas (§3.1 y §3.9)
    world = bpy.data.worlds.new("World_Ricks")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.14, 0.17, 0.22, 1.0)
        bg.inputs["Strength"].default_value = 0.28

    # 1. FUENTE ESCENA 1 (Aula): Sol real por ventana izquierda + deriva de nubes (§3.2 y §3.7)
    sun_data = bpy.data.lights.new("Sol_Ventana", type="SUN")
    sun_data.energy = 4.2
    sun_data.color = (1.0, 0.94, 0.84)
    sun_data.angle = math.radians(2.5)
    if hasattr(sun_data, "use_shadow"):
        sun_data.use_shadow = True

    sun_obj = bpy.data.objects.new("Sol_Ventana", sun_data)
    link_obj(sun_obj, col_lights)
    sun_obj.location = (-4.5, -0.5, 2.8)
    sun_obj.rotation_euler = (math.radians(54.0), math.radians(-42.0), math.radians(-18.0))

    # Deriva suave de nubes en Escena 1 + apagado durante el whip-move
    for f in range(1, f_at(timing["scene1_end"]) + 1, 15):
        sun_data.energy = 4.1 + 0.45 * math.sin(f * 0.08)
        sun_data.keyframe_insert("energy", frame=f)
    sun_data.energy = 4.2
    sun_data.keyframe_insert("energy", frame=f_at(timing["scene1_end"]))
    sun_data.energy = 0.0
    sun_data.keyframe_insert("energy", frame=f_at(timing["whip_end"]))
    set_all_bezier(sun_data)

    # 2. FUENTE ESCENAS 2 Y 3 (Interior del congelador): Luz puntual fría motivada (§3.6 y §3.8)
    fridge_light = bpy.data.lights.new("Luz_Interior_Congelador", type="POINT")
    fridge_light.energy = 0.0
    fridge_light.color = (0.72, 0.89, 1.0)
    fridge_light.shadow_soft_size = 0.18
    if hasattr(fridge_light, "use_shadow"):
        fridge_light.use_shadow = True

    fl_obj = bpy.data.objects.new("Luz_Interior_Congelador", fridge_light)
    link_obj(fl_obj, col_lights)
    fl_obj.location = (8.5, 1.24, 1.56)

    fridge_light.energy = 0.0
    fridge_light.keyframe_insert("energy", frame=f_at(timing["scene1_end"]))
    fridge_light.energy = 95.0
    fridge_light.keyframe_insert("energy", frame=f_at(timing["whip_end"]))
    # Revelación ("Verás,") mantiene exactamente la misma luz (§3.6)
    fridge_light.energy = 95.0
    fridge_light.keyframe_insert("energy", frame=f_at(timing["duration"]))
    set_all_bezier(fridge_light)


# ==============================================================================
# ANIMACIÓN DE PERSONAJES Y CÁMARA ÚNICA CONTINUA (0 cortes duros)
# ==============================================================================
def animate_characters(timing):
    # --- ERASTO (Camisa azul): Aula -> Cocina frente al congelador ---
    erasto = StickCharacter("Erasto", (0.20, 0.44, 0.78), (0.16, 0.18, 0.24), (-0.52, -0.15, 0.0), yaw_deg=-15)
    erasto.set_expression(1, "neutral")

    # Pose 1: Anticipación antes de señalar el vaso 100°C
    erasto.pose(1, hip_sway=-0.02, crouch=0.01, chest_yaw=-10, head_yaw=-12, head_pitch=-8, active_arm="R", arm_pitch=-15, elbow_pitch=20)
    erasto.pose(f_at(0.45), hip_sway=-0.03, crouch=0.025, chest_yaw=-16, head_yaw=-14, head_pitch=-10, active_arm="R", arm_pitch=-22, elbow_pitch=15)
    # Acción: señala el vaso con overshoot ligero y asentamiento
    erasto.pose(f_at(0.95), hip_sway=0.025, crouch=0.0, chest_yaw=14, head_yaw=10, head_pitch=-14, active_arm="R", arm_pitch=68, elbow_pitch=18)
    erasto.pose(f_at(1.20), hip_sway=0.020, crouch=0.005, chest_yaw=11, head_yaw=8, head_pitch=-12, active_arm="R", arm_pitch=62, elbow_pitch=22)

    # Reacción cuando la clase se ríe (expresión triste: cejas primero, parpadeo, boca)
    erasto.set_expression(f_at(3.9), "triste")
    erasto.pose(f_at(3.8), hip_sway=0.020, crouch=0.005, chest_yaw=8, head_yaw=5, head_pitch=-10, active_arm="R", arm_pitch=55, elbow_pitch=25)
    erasto.pose(f_at(4.5), hip_sway=-0.025, crouch=0.03, chest_yaw=-4, chest_pitch=8, head_yaw=-6, head_pitch=-18, active_arm="R", arm_pitch=10, elbow_pitch=15)

    # Traslado fuera de cuadro durante el whip-move hacia la cocina (frente al congelador y=0.28)
    erasto.arm.keyframe_insert("location", frame=f_at(timing["scene1_end"]))
    erasto.arm.keyframe_insert("rotation_euler", frame=f_at(timing["scene1_end"]))
    erasto.arm.location = (8.24, 0.26, 0.0)
    erasto.arm.rotation_euler = (0.0, 0.0, math.radians(172.0))  # Mirando al congelador (+Y)
    erasto.arm.keyframe_insert("location", frame=f_at(timing["whip_end"]))
    erasto.arm.keyframe_insert("rotation_euler", frame=f_at(timing["whip_end"]))

    # Escena 2: Mete su vaso hirviendo con anticipación y overshoot
    erasto.set_expression(f_at(timing["rival_put"]), "neutral")
    erasto.pose(f_at(timing["rival_put"] + 0.15), hip_sway=0.03, crouch=0.03, chest_yaw=-12, head_yaw=-6, head_pitch=-8, active_arm="R", arm_pitch=-18, elbow_pitch=25)
    erasto.pose(f_at(timing["erasto_put"]), hip_sway=-0.025, crouch=0.01, chest_yaw=10, chest_pitch=10, head_yaw=4, head_pitch=-12, active_arm="R", arm_pitch=76, elbow_pitch=12)
    erasto.pose(f_at(timing["erasto_put"] + 0.25), hip_sway=-0.020, crouch=0.015, chest_yaw=8, chest_pitch=8, head_yaw=4, head_pitch=-10, active_arm="R", arm_pitch=70, elbow_pitch=16)

    # Escena 3: Gana y explica el efecto Mpemba ("Verás, la evaporación...")
    erasto.set_expression(f_at(timing["freeze_win"] - 0.1), "feliz")
    erasto.pose(f_at(timing["reveal_start"] + 0.2), hip_sway=0.025, crouch=0.0, chest_yaw=6, chest_pitch=4, head_yaw=5, head_pitch=-14, active_arm="R", arm_pitch=64, elbow_pitch=24)
    erasto.pose(f_at(timing["duration"]), hip_sway=0.015, crouch=0.005, chest_yaw=4, chest_pitch=2, head_yaw=3, head_pitch=-12, active_arm="R", arm_pitch=58, elbow_pitch=28)
    erasto.finalize_curves()

    # --- COMPAÑERO EN AULA (Camisa verde): Se ríe al fondo ---
    comp = StickCharacter("Companero", (0.28, 0.58, 0.36), (0.20, 0.20, 0.22), (0.85, 0.65, 0.0), yaw_deg=25)
    comp.set_expression(1, "neutral")
    comp.pose(1, hip_sway=0.0, crouch=0.0, chest_yaw=10, head_yaw=15, head_pitch=-5, active_arm="L", arm_pitch=8, elbow_pitch=20)
    comp.set_expression(f_at(3.6), "sonrisa_dientes")
    comp.pose(f_at(3.7), hip_sway=-0.03, crouch=0.035, chest_yaw=18, chest_pitch=-10, head_yaw=20, head_pitch=12, active_arm="L", arm_pitch=48, elbow_pitch=55)
    comp.pose(f_at(4.3), hip_sway=0.025, crouch=0.02, chest_yaw=14, chest_pitch=-6, head_yaw=18, head_pitch=8, active_arm="L", arm_pitch=42, elbow_pitch=50)
    comp.finalize_curves()

    # --- RIVAL EN COCINA (Camisa roja): Mete vaso 35°C confiándose ---
    rival = StickCharacter("Rival", (0.76, 0.24, 0.22), (0.18, 0.18, 0.22), (8.76, 0.30, 0.0), yaw_deg=188)
    rival.set_expression(f_at(timing["whip_end"]), "sonrisa_dientes")
    rival.pose(f_at(timing["whip_end"]), hip_sway=-0.025, crouch=0.02, chest_yaw=12, head_yaw=8, head_pitch=-10, active_arm="L", arm_pitch=-15, elbow_pitch=20)
    rival.pose(f_at(timing["rival_put"]), hip_sway=0.025, crouch=0.01, chest_yaw=-8, chest_pitch=8, head_yaw=-4, head_pitch=-12, active_arm="L", arm_pitch=74, elbow_pitch=14)
    rival.pose(f_at(timing["rival_put"] + 0.3), hip_sway=0.020, crouch=0.0, chest_yaw=-5, chest_pitch=0, head_yaw=-10, head_pitch=4, active_arm="L", arm_pitch=22, elbow_pitch=35)
    # Se sorprende/entristece al ver que el vaso de Erasto se congela primero
    rival.set_expression(f_at(timing["freeze_win"]), "triste")
    rival.pose(f_at(timing["freeze_win"] + 0.3), hip_sway=-0.02, crouch=0.025, chest_yaw=-14, chest_pitch=6, head_yaw=-18, head_pitch=-14, active_arm="L", arm_pitch=10, elbow_pitch=20)
    rival.finalize_curves()


def setup_continuous_camera(timing):
    """
    §2 y §2b: UNA sola cámara virtual continua.
    0 cortes duros, en movimiento >85% del tiempo, whip-move de 0.4 s y POV contrapicado.
    """
    col_cam = get_or_create_collection("Camera")
    cam_data = bpy.data.cameras.new("Camara_Ricks")
    cam_data.lens = 28.0
    cam_data.clip_start = 0.05

    cam = bpy.data.objects.new("Camara_Ricks", cam_data)
    link_obj(cam, col_cam)
    bpy.context.scene.camera = cam

    # Target vacío con TrackTo para encuadre orgánico y suave
    target = bpy.data.objects.new("Camara_Target", None)
    link_obj(target, col_cam)

    track = cam.constraints.new(type="TRACK_TO")
    track.target = target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    # Keyframes Escena 1 (Aula: deriva suave + zoom al vaso humeante y reacción)
    cam_keys = [
        (1, (0.55, -2.45, 1.38), (-0.25, -0.15, 1.12)),
        (f_at(2.6), (0.15, -1.85, 1.18), (-0.25, -0.45, 0.96)),
        (f_at(timing["scene1_end"]), (-0.05, -2.05, 1.32), (-0.15, 0.05, 1.18)),
        # Whip-move rápido (0.4 s) hacia el interior del congelador (POV contrapicado)
        (f_at(timing["whip_end"]), (8.50, 1.44, 1.02), (8.50, 0.65, 1.16)),
        # Escena 2 (POV desde dentro del congelador mirando los vasos y a los personajes)
        (f_at(timing["rival_put"]), (8.58, 1.42, 1.01), (8.62, 0.60, 1.14)),
        (f_at(timing["erasto_put"]), (8.42, 1.42, 1.01), (8.38, 0.60, 1.14)),
        (f_at(timing["freeze_win"]), (8.46, 1.36, 1.00), (8.34, 0.78, 1.04)),
        # Escena 3 (Revelación: zoom suave hacia ambos vasos y Erasto, sin salto)
        (f_at(timing["reveal_start"] + 1.8), (8.48, 1.32, 1.02), (8.42, 0.72, 1.08)),
        (f_at(timing["duration"]), (8.44, 1.38, 1.05), (8.32, 0.55, 1.22)),
    ]

    for fr, c_loc, t_loc in cam_keys:
        cam.location = c_loc
        cam.keyframe_insert("location", frame=fr)
        target.location = t_loc
        target.keyframe_insert("location", frame=fr)

    set_all_bezier(cam)
    set_all_bezier(target)


# ==============================================================================
# CONFIGURACIÓN DE RENDER EEVEE Y EJECUCIÓN (PREVIEW vs FULL)
# ==============================================================================
def configure_render(timing, out_dir="render_frames"):
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = f_at(timing["duration"])
    scene.render.fps = FPS

    # Motor Eevee gratuito (compatible Blender 3.6 y 4.2+)
    engines = [e.identifier for e in scene.render.bl_rna.properties["engine"].enum_items]
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"

    if hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = 16
        if hasattr(scene.eevee, "use_shadows"):
            scene.eevee.use_shadows = True

    scene.render.resolution_x = RES_X
    scene.render.resolution_y = RES_Y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    # Gestión de color equilibrada (contraste sin quemar los blancos)
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"
    scene.view_settings.exposure = 0.0

    os.makedirs(out_dir, exist_ok=True)
    scene.render.filepath = os.path.join(out_dir, "frame_")


def main():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    mode = "preview" if "--preview" in argv else "full"

    clear_scene()
    timing = load_timing("words.json")
    buildWorld(timing)
    animate_characters(timing)
    setup_lighting(timing)
    setup_continuous_camera(timing)
    configure_render(timing, out_dir="render_frames")

    scene = bpy.context.scene
    if mode == "preview":
        # §3.10: Render de UN fotograma por plano para verificar luz y sombras antes del render completo
        os.makedirs("preview_luz", exist_ok=True)
        check_frames = {
            "plano_1_aula": f_at(1.5),
            "plano_2_congelador": f_at(timing["erasto_put"] + 0.4),
            "plano_3_revelacion": f_at(timing["reveal_start"] + 1.5),
        }
        for label, fr in check_frames.items():
            scene.frame_set(fr)
            scene.render.filepath = os.path.join("preview_luz", f"{label}.png")
            bpy.ops.render.render(write_still=True)
        print("OK: 3 fotogramas de verificación guardados en ./preview_luz/")
    else:
        bpy.ops.render.render(animation=True)
        print(f"OK: {scene.frame_end} fotogramas renderizados en ./render_frames/")


if __name__ == "__main__":
    main()
