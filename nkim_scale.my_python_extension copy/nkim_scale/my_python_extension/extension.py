# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES.
# All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import omni.ext
import omni.kit.commands# Newimport omni.usd# Newfrom typing import List# New

class NKIM_ScaleIncrement(omni.kit.commands.Command):
    def __init__(self, prim_paths):
        self.prim_paths = prim_paths
        self.stage = omni.usd.get_context().get_stage()

    def do(self):
        self.set_scale()

    def undo(self):
        self.set_scale(True)

    def set_scale(self, undo: bool):
        #print("set_scale")
        for path in self.prim_paths:
            prim = self.stage.GetPrimAtPath(path)
            old_scale = prim.GetAttribute('xformOp:scale').Get()
            #print(old_scale)
            new_scale = tuple(x + 1 for x in old_scale)
            #print(new_scale)
            if undo:
                new_scale = tuple(x - 1 for x in old_scale)
            prim.GetAttribute('xformOp:scale').Set(new_scale)
