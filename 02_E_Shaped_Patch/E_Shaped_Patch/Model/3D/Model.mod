'# MWS Version: Version 2019.0 - Sep 20 2018 - ACIS 28.0.2 -

'# length = mm
'# frequency = GHz
'# time = ns
'# frequency range: fmin = fmin fmax = fmax
'# created = '[VERSION]2019.0|28.0.2|20180920[/VERSION]


'@ use template: Antenna - Planar_1.cfg

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
'set the units
With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Voltage "V"
    .Resistance "Ohm"
    .Inductance "H"
    .TemperatureUnit  "Celsius"
    .Time "ns"
    .Current "A"
    .Conductance "Siemens"
    .Capacitance "F"
End With

ThermalSolver.AmbientTemperature "0"

'----------------------------------------------------------------------------

'set the frequency range
Solver.FrequencyRange "0.75", "1.15"

'----------------------------------------------------------------------------

Plot.DrawBox True

With Background
     .Type "Normal"
     .Epsilon "1.0"
     .Mu "1.0"
     .XminSpace "0.0"
     .XmaxSpace "0.0"
     .YminSpace "0.0"
     .YmaxSpace "0.0"
     .ZminSpace "0.0"
     .ZmaxSpace "0.0"
End With

With Boundary
     .Xmin "expanded open"
     .Xmax "expanded open"
     .Ymin "expanded open"
     .Ymax "expanded open"
     .Zmin "expanded open"
     .Zmax "expanded open"
     .Xsymmetry "none"
     .Ysymmetry "none"
     .Zsymmetry "none"
End With

' optimize mesh settings for planar structures

With Mesh
     .MergeThinPECLayerFixpoints "True"
     .RatioLimit "20"
     .AutomeshRefineAtPecLines "True", "6"
     .FPBAAvoidNonRegUnite "True"
     .ConsiderSpaceForLowerMeshLimit "False"
     .MinimumStepNumber "5"
     .AnisotropicCurvatureRefinement "True"
     .AnisotropicCurvatureRefinementFSM "True"
End With

With MeshSettings
     .SetMeshType "Hex"
     .Set "RatioLimitGeometry", "20"
     .Set "EdgeRefinementOn", "1"
     .Set "EdgeRefinementRatio", "6"
End With

With MeshSettings
     .SetMeshType "HexTLM"
     .Set "RatioLimitGeometry", "20"
End With

With MeshSettings
     .SetMeshType "Tet"
     .Set "VolMeshGradation", "1.5"
     .Set "SrfMeshGradation", "1.5"
End With

' change mesh adaption scheme to energy
' 		(planar structures tend to store high energy
'     	 locally at edges rather than globally in volume)

MeshAdaption3D.SetAdaptionStrategy "Energy"

' switch on FD-TET setting for accurate farfields

FDSolver.ExtrudeOpenBC "True"

PostProcess1D.ActivateOperation "vswr", "true"
PostProcess1D.ActivateOperation "yz-matrices", "true"

With FarfieldPlot
	.ClearCuts ' lateral=phi, polar=theta
	.AddCut "lateral", "0", "1"
	.AddCut "lateral", "90", "1"
	.AddCut "polar", "90", "1"
End With

'----------------------------------------------------------------------------

With MeshSettings
     .SetMeshType "Hex"
     .Set "Version", 1%
End With

With Mesh
     .MeshType "PBA"
End With

'set the solver type
ChangeSolverType("HF Time Domain")

'----------------------------------------------------------------------------




'@ Units and time-domain solver

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
ChangeSolverType "HF Time Domain"
With Solver
 .FrequencyRange "fmin", "fmax"
End With


'@ FR4 dielectric

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "FR4_Model"
 .Type "Normal"
 .Epsilon "epsR"
 .Mue "1"
 .TanD "tanD"
 .TanDFreq "f0"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Colour "0.12", "0.48", "0.39"
 .Create
End With


'@ Copper conductor

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "Copper_Model"
 .Type "Normal"
 .Epsilon "1"
 .Mue "1"
 .Kappa "sigmaCu"
 .Colour "0.85", "0.57", "0.23"
 .Create
End With


'@ Substrate

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Substrate"
 .Component "Antenna"
 .Material "FR4_Model"
 .Xrange "-Wp/2-marginX", "Wp/2+marginX"
 .Yrange "-Lf", "Lp+marginTop"
 .Zrange "0", "h"
 .Create
End With


'@ Full ground plane

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Ground"
 .Component "Antenna"
 .Material "Copper_Model"
 .Xrange "-Wp/2-marginX", "Wp/2+marginX"
 .Yrange "-Lf", "Lp+marginTop"
 .Zrange "-tCu", "0"
 .Create
End With


'@ Radiating patch

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Patch"
 .Component "Antenna"
 .Material "Copper_Model"
 .Xrange "-Wp/2", "Wp/2"
 .Yrange "0", "Lp"
 .Zrange "h", "h+tCu"
 .Create
End With


'@ Connected feed

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Feed"
 .Component "Antenna"
 .Material "Copper_Model"
 .Xrange "-Wf/2", "Wf/2"
 .Yrange "-Lf", "1"
 .Zrange "h", "h+tCu"
 .Create
End With
Solid.Add "Antenna:Patch", "Antenna:Feed"


'@ LeftOpenSlot

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "LeftOpenSlot"
 .Component "Antenna"
 .Material "Vacuum"
 .Xrange "-Wp/6-Ws/2", "-Wp/6+Ws/2"
 .Yrange "Lp-Ls", "Lp+1"
 .Zrange "h-tCu", "h+2*tCu"
 .Create
End With
Solid.Subtract "Antenna:Patch", "Antenna:LeftOpenSlot"


'@ RightOpenSlot

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "RightOpenSlot"
 .Component "Antenna"
 .Material "Vacuum"
 .Xrange "Wp/6-Ws/2", "Wp/6+Ws/2"
 .Yrange "Lp-Ls", "Lp+1"
 .Zrange "h-tCu", "h+2*tCu"
 .Create
End With
Solid.Subtract "Antenna:Patch", "Antenna:RightOpenSlot"


'@ Radiation boundary

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Boundary
 .Xmin "expanded open"
 .Xmax "expanded open"
 .Ymin "expanded open"
 .Ymax "expanded open"
 .Zmin "expanded open"
 .Zmax "expanded open"
 .Xsymmetry "none"
 .Ysymmetry "none"
 .Zsymmetry "none"
End With


'@ Discrete feed - verify contacts before solving

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With DiscretePort
 .Reset
 .PortNumber "1"
 .Type "SParameter"
 .Impedance "50"
 .Voltage "1"
 .Current "1"
 .SetP1 "False", "0", "-Lf+feedInsetPort", "0"
 .SetP2 "False", "0", "-Lf+feedInsetPort", "h"
 .LocalCoordinates "False"
 .Radius "0"
 .Create
End With


'@ Farfield 0.9 GHz

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Monitor
 .Reset
 .Name "farfield (f=0.9)"
 .Domain "Frequency"
 .FieldType "Farfield"
 .Frequency "0.9"
 .Create
End With


'@ Fit model view

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
Plot.ZoomToStructure


'@ Units and time-domain solver

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
ChangeSolverType "HF Time Domain"
With Solver
 .FrequencyRange "fmin", "fmax"
End With


'@ FR4 dielectric

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "FR4_Model"
 .Type "Normal"
 .Epsilon "epsR"
 .Mue "1"
 .TanD "tanD"
 .TanDFreq "f0"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Colour "0.12", "0.48", "0.39"
 .Create
End With


'@ Copper conductor

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "Copper_Model"
 .Type "Normal"
 .Epsilon "1"
 .Mue "1"
 .Kappa "sigmaCu"
 .Colour "0.85", "0.57", "0.23"
 .Create
End With


'@ Connected feed

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Feed"
 .Component "Antenna"
 .Material "Copper_Model"
 .Xrange "-Wf/2", "Wf/2"
 .Yrange "-Lf", "1"
 .Zrange "h", "h+tCu"
 .Create
End With
Solid.Add "Antenna:Patch", "Antenna:Feed"


'@ Radiation boundary

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Boundary
 .Xmin "expanded open"
 .Xmax "expanded open"
 .Ymin "expanded open"
 .Ymax "expanded open"
 .Zmin "expanded open"
 .Zmax "expanded open"
 .Xsymmetry "none"
 .Ysymmetry "none"
 .Zsymmetry "none"
End With


'@ Discrete feed - verify contacts before solving

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With DiscretePort
 .Reset
 .PortNumber "1"
 .Type "SParameter"
 .Impedance "50"
 .Voltage "1"
 .Current "1"
 .SetP1 "False", "0", "-Lf+feedInsetPort", "0"
 .SetP2 "False", "0", "-Lf+feedInsetPort", "h"
 .LocalCoordinates "False"
 .Radius "0"
 .Create
End With


'@ Farfield 0.9 GHz

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Monitor
 .Reset
 .Name "farfield (f=0.9)"
 .Domain "Frequency"
 .FieldType "Farfield"
 .Frequency "0.9"
 .Create
End With


'@ Fit model view

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
Plot.ZoomToStructure


'@ Units and time-domain solver

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Units
 .Geometry "mm"
 .Frequency "GHz"
 .Time "ns"
End With
ChangeSolverType "HF Time Domain"
With Solver
 .FrequencyRange "fmin", "fmax"
End With


'@ FR4 dielectric

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "FR4_Model"
 .Type "Normal"
 .Epsilon "epsR"
 .Mue "1"
 .TanD "tanD"
 .TanDFreq "f0"
 .TanDGiven "True"
 .TanDModel "ConstTanD"
 .Colour "0.12", "0.48", "0.39"
 .Create
End With


'@ Copper conductor

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Material
 .Reset
 .Name "Copper_Model"
 .Type "Normal"
 .Epsilon "1"
 .Mue "1"
 .Kappa "sigmaCu"
 .Colour "0.85", "0.57", "0.23"
 .Create
End With


'@ Connected feed

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Brick
 .Reset
 .Name "Feed"
 .Component "Antenna"
 .Material "Copper_Model"
 .Xrange "-Wf/2", "Wf/2"
 .Yrange "-Lf", "1"
 .Zrange "h", "h+tCu"
 .Create
End With
Solid.Add "Antenna:Patch", "Antenna:Feed"


'@ Radiation boundary

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Boundary
 .Xmin "expanded open"
 .Xmax "expanded open"
 .Ymin "expanded open"
 .Ymax "expanded open"
 .Zmin "expanded open"
 .Zmax "expanded open"
 .Xsymmetry "none"
 .Ysymmetry "none"
 .Zsymmetry "none"
End With


'@ Discrete feed - verify contacts before solving

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With DiscretePort
 .Reset
 .PortNumber "1"
 .Type "SParameter"
 .Impedance "50"
 .Voltage "1"
 .Current "1"
 .SetP1 "False", "0", "-Lf+feedInsetPort", "0"
 .SetP2 "False", "0", "-Lf+feedInsetPort", "h"
 .LocalCoordinates "False"
 .Radius "0"
 .Create
End With


'@ Farfield 0.9 GHz

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
With Monitor
 .Reset
 .Name "farfield (f=0.9)"
 .Domain "Frequency"
 .FieldType "Farfield"
 .Frequency "0.9"
 .Create
End With


'@ Fit model view

'[VERSION]2019.0|28.0.2|20180920[/VERSION]
Plot.ZoomToStructure


