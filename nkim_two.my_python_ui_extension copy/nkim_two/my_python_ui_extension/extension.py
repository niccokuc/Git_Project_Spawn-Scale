# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import omni.ext
import omni.usd
import omni.kit.commands
import omni.ui as ui
from typing import List
from pxr import UsdGeom, Gf

def some_public_function(x: int):
    print(f"[nkim_two.my_python_ui_extension] some_public_function was called with {x}")
    return x ** x


class NKIM_Spawner(omni.ext.IExt):
    def on_startup(self, _ext_id):
        print("[nkim_two.my_python_ui_extension] Extension startup")

        self._count = 0
        self._window = ui.Window(
            "NKIM Two Python UI Extension", width=300, height=300
        )
        with self._window.frame:
            with ui.VStack():
#                print("Before Click")
                def get_selection() -> List[str]:
                    """Get the list of currently selected prims"""
                    return omni.usd.get_context().get_selection().get_selected_prim_paths()

                def on_click(prim_type):
                    #print("clicked!")
                    if prim_type == "Scale":
                    #    print("Scale selected")
                        prim_paths = get_selection()
                    #    print(prim_paths)
                        omni.kit.commands.execute('NKIM_ScaleIncrement', prim_paths=prim_paths)
                    else:
                    #    print("Anothe Spawn")
                        omni.kit.commands.execute('CreateMeshPrimWithDefaultXform',prim_type=prim_type)

                ui.Button("Spawn Cube", clicked_fn=lambda: on_click("Cube"))
                ui.Button("Spawn Cone", clicked_fn=lambda: on_click("Cone"))
                ui.Button("Spawn Cylinder", clicked_fn=lambda: on_click("Cylinder"))
                ui.Button("Spawn Disk", clicked_fn=lambda: on_click("Disk"))
                ui.Button("Spawn Plane", clicked_fn=lambda: on_click("Plane"))
                ui.Button("Spawn Sphere", clicked_fn=lambda: on_click("Sphere"))
                ui.Button("Spawn Torus", clicked_fn=lambda: on_click("Torus"))
                ui.Button("Scale Me", clicked_fn=lambda: on_click("Scale"))

    def on_shutdown(self):
        print("[nkim_two.my_python_ui_extension] Extension shutdown")
