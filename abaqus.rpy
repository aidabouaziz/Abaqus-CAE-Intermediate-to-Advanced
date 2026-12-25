# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2024 replay file
# Internal Version: 2023_09_21-13.55.25 RELr426 190762
# Run by aida on Tue Dec 22 14:56:23 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(0.0, 0.0), width=194.171875, 
    height=132.701400756836)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].maximize()
from caeModules import *
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=ON)
s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.4)
g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
s.sketchOptions.setValues(viewStyle=AXISYM)
s.setPrimaryObject(option=STANDALONE)
s.ConstructionLine(point1=(0.0, -0.2), point2=(0.0, 0.2))
s.FixedConstraint(entity=g[2])
s.rectangle(point1=(0.0, 0.0), point2=(0.1, 0.00082))
session.viewports['Viewport: 1'].view.fitView()
p = mdb.models['Model-1'].Part(name='Blank', dimensionality=AXISYMMETRIC, 
    type=DEFORMABLE_BODY)
p = mdb.models['Model-1'].parts['Blank']
p.BaseShell(sketch=s)
s.unsetPrimaryObject()
p = mdb.models['Model-1'].parts['Blank']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
del mdb.models['Model-1'].sketches['__profile__']
mdb.saveAs(pathName='C:/temp/Deep_Drawing/Deep_Drawing_CAX4R')
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
s1 = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.4)
g, v, d, c = s1.geometry, s1.vertices, s1.dimensions, s1.constraints
s1.sketchOptions.setValues(viewStyle=AXISYM)
s1.setPrimaryObject(option=STANDALONE)
s1.ConstructionLine(point1=(0.0, -0.2), point2=(0.0, 0.2))
s1.FixedConstraint(entity=g[2])
s1.Line(point1=(0.05125, -0.06), point2=(0.05125, -0.005))
s1.VerticalConstraint(entity=g[3], addUndoState=False)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.fitView()
s1.Line(point1=(0.05625, 0.0), point2=(0.1, 0.0))
s1.HorizontalConstraint(entity=g[4], addUndoState=False)
session.viewports['Viewport: 1'].view.fitView()
s1.ArcByCenterEnds(center=(0.05625, -0.005), point1=(0.05625, 0.0), point2=(
    0.05125, -0.005), direction=COUNTERCLOCKWISE)
session.viewports['Viewport: 1'].view.fitView()
p = mdb.models['Model-1'].Part(name='Die', dimensionality=AXISYMMETRIC, 
    type=ANALYTIC_RIGID_SURFACE)
p = mdb.models['Model-1'].parts['Die']
p.AnalyticRigidSurf2DPlanar(sketch=s1)
s1.unsetPrimaryObject()
p = mdb.models['Model-1'].parts['Die']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
del mdb.models['Model-1'].sketches['__profile__']
p = mdb.models['Model-1'].parts['Die']
p.ReferencePoint(point=(0.1, -0.05, 0.0))
#: 
#: Point 1: 56.25E-03, 0., 0.  Point 2: 56.25E-03, -5.E-03, 0.
#:    Distance: 5.E-03  Components: 0., -5.E-03, 0.
s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.4)
g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
s.sketchOptions.setValues(viewStyle=AXISYM)
s.setPrimaryObject(option=STANDALONE)
s.ConstructionLine(point1=(0.0, -0.2), point2=(0.0, 0.2))
s.FixedConstraint(entity=g[2])
s.Line(point1=(0.05, 0.06), point2=(0.05, 0.002250782))
s.VerticalConstraint(entity=g[3], addUndoState=False)
session.viewports['Viewport: 1'].view.fitView()
s.ArcByCenterEnds(center=(0.0, 1.001), point1=(0.0, 0.001), point2=(0.05, 
    0.002250782), direction=COUNTERCLOCKWISE)
session.viewports['Viewport: 1'].view.fitView()
s.FilletByRadius(radius=0.013, curve1=g[3], nearPoint1=(0.0496855974197388, 
    0.0148338936269283), curve2=g[4], nearPoint2=(0.0234221573919058, 
    0.00156618468463421))
session.viewports['Viewport: 1'].view.fitView()
p = mdb.models['Model-1'].Part(name='Punch', dimensionality=AXISYMMETRIC, 
    type=ANALYTIC_RIGID_SURFACE)
p = mdb.models['Model-1'].parts['Punch']
p.AnalyticRigidSurf2DPlanar(sketch=s)
s.unsetPrimaryObject()
p = mdb.models['Model-1'].parts['Punch']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
del mdb.models['Model-1'].sketches['__profile__']
p = mdb.models['Model-1'].parts['Punch']
p.ReferencePoint(point=(0.0, 0.05, 0.0))
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
s1 = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.4)
g, v, d, c = s1.geometry, s1.vertices, s1.dimensions, s1.constraints
s1.sketchOptions.setValues(viewStyle=AXISYM)
s1.setPrimaryObject(option=STANDALONE)
s1.ConstructionLine(point1=(0.0, -0.2), point2=(0.0, 0.2))
s1.FixedConstraint(entity=g[2])
s1.Line(point1=(0.1, 0.00082), point2=(0.0563, 0.00082))
s1.HorizontalConstraint(entity=g[3], addUndoState=False)
s1.Line(point1=(0.05625, 0.00087), point2=(0.05625, 0.06))
s1.VerticalConstraint(entity=g[4], addUndoState=False)
s1.ArcByCenterEnds(center=(0.0563, 0.00087), point1=(0.05625, 0.00087), 
    point2=(0.0563, 0.00082), direction=COUNTERCLOCKWISE)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.20061, 
    farPlane=0.264187, width=0.222921, height=0.113715, cameraPosition=(
    0.0773637, 0.0488814, 0.232399), cameraTarget=(0.0773637, 0.0488814, 0))
s1.ArcByCenterEnds(center=(0.0563, 0.00087), point1=(0.05625, 0.00087), 
    point2=(0.0563, 0.00082), direction=COUNTERCLOCKWISE)
s1.unsetPrimaryObject()
del mdb.models['Model-1'].sketches['__profile__']
s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.4)
g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
s.sketchOptions.setValues(viewStyle=AXISYM)
s.setPrimaryObject(option=STANDALONE)
s.ConstructionLine(point1=(0.0, -0.2), point2=(0.0, 0.2))
s.FixedConstraint(entity=g[2])
s.Line(point1=(0.1, 0.00082), point2=(0.0563, 0.00082))
s.HorizontalConstraint(entity=g[3], addUndoState=False)
s.Line(point1=(0.05625, 0.00087), point2=(0.05625, 0.06))
s.VerticalConstraint(entity=g[4], addUndoState=False)
s.ArcByCenterEnds(center=(0.0563, 0.00087), point1=(0.05625, 0.015), point2=(
    0.07, 0.00082), direction=CLOCKWISE)
s.CoincidentConstraint(entity1=v[4], entity2=g[4], addUndoState=False)
s.CoincidentConstraint(entity1=v[5], entity2=g[3], addUndoState=False)
s.delete(objectList=(g[5], ))
session.viewports['Viewport: 1'].view.fitView()
s.unsetPrimaryObject()
del mdb.models['Model-1'].sketches['__profile__']
cliCommand("""exec(""\"
from abaqus import *
from abaqusConstants import *

model = mdb.models['Model-1']

s = model.ConstrainedSketch(
    name='Holder-Profile',
    sheetSize=0.4
)

s.ConstructionLine(
    point1=(0.0,-0.1),
    point2=(0.0,0.1)
)

s.Line(
    point1=(0.1,0.00082),
    point2=(0.05630,0.00082)
)

s.ArcByCenterEnds(
    center=(0.05630,0.00087),
    point1=(0.05630,0.00082),
    point2=(0.05625,0.00087),
    direction=CLOCKWISE
)

s.Line(
    point1=(0.05625,0.00087),
    point2=(0.05625,0.06)
)

p = model.Part(
    name='Holder',
    dimensionality=AXISYMMETRIC,
    type=ANALYTIC_RIGID_SURFACE
)

p.AnalyticRigidSurf2DPlanar(sketch=s)

p.ReferencePoint(point=(0.1,0.05,0.0))

session.viewports['Viewport: 1'].setValues(
    displayedObject=p
)

session.viewports['Viewport: 1'].view.fitView()

mdb.save()

print('BLANK HOLDER CREATED')
\"\"\")""")
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
#: BLANK HOLDER CREATED
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.244095, 
    farPlane=0.24651, width=0.00869118, height=0.004229, 
    viewOffsetX=0.00747755, viewOffsetY=-0.0290904)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.245133, 
    farPlane=0.245471, width=0.00119089, height=0.000579468, 
    viewOffsetX=0.00651435, viewOffsetY=-0.0295368)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.244278, 
    farPlane=0.246327, width=0.00737986, height=0.00359093, 
    viewOffsetX=0.00729127, viewOffsetY=-0.0289198)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.245031, 
    farPlane=0.245573, width=0.00190499, height=0.00092694, 
    viewOffsetX=0.00633336, viewOffsetY=-0.02932)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].partDisplay.setValues(sectionAssignments=ON, 
    engineeringFeatures=ON)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=OFF)
p = mdb.models['Model-1'].parts['Blank']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
mdb.models['Model-1'].Material(name='Steel')
mdb.models['Model-1'].materials['Steel'].Elastic(table=((210000000000.0, 0.3), 
    ))
mdb.models['Model-1'].materials['Steel'].Plastic(scaleStress=None, table=((
    91294000.0, 0.0), (101290000.0, 0.00021052), (111290000.0, 0.00052686), (
    121290000.0, 0.00097685), (131290000.0, 0.0015923), (141290000.0, 
    0.002409), (151290000.0, 0.0034674), (161290000.0, 0.004812), (171290000.0, 
    0.0064921), (181290000.0, 0.0085618), (191290000.0, 0.01108), (201290000.0, 
    0.01411), (211290000.0, 0.017723), (221290000.0, 0.021991), (231290000.0, 
    0.026994), (241290000.0, 0.032819), (251290000.0, 0.039556), (261290000.0, 
    0.047301), (271290000.0, 0.056159), (281290000.0, 0.066236), (291290000.0, 
    0.077648), (301290000.0, 0.090516), (311290000.0, 0.10497), (321290000.0, 
    0.12114), (331290000.0, 0.13916), (341290000.0, 0.15919), (351290000.0, 
    0.18138), (361290000.0, 0.20588), (371290000.0, 0.23287), (381290000.0, 
    0.26252), (391290000.0, 0.29502), (401290000.0, 0.33054), (411290000.0, 
    0.36929), (421290000.0, 0.41147), (431290000.0, 0.45729), (441290000.0, 
    0.50696), (451290000.0, 0.56073), (461290000.0, 0.61881), (471290000.0, 
    0.68145), (481290000.0, 0.7489), (491290000.0, 0.82142), (501290000.0, 
    0.89928), (511290000.0, 0.98274)))
mdb.models['Model-1'].HomogeneousSolidSection(name='Section-Blank', 
    material='Steel', thickness=None)
p = mdb.models['Model-1'].parts['Blank']
p.DatumCsysByThreePoints(name='Datum csys-1', coordSysType=CARTESIAN, origin=(
    0.0, 0.0, 0.0), point1=(0.1, 0.0, 0.0), point2=(0.0, 0.01, 0.0))
p = mdb.models['Model-1'].parts['Blank']
p.DatumCsysByThreePoints(name='Datum csys-2', coordSysType=CARTESIAN, origin=(
    0.0, 0.0, 0.0), point1=(0.1, 0.0, 0.0), point2=(0.0, 0.01, 0.0))
p = mdb.models['Model-1'].parts['Blank']
del p.features['Datum csys-2']
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
faces = f.getSequenceFromMask(mask=('[#1 ]', ), )
region = regionToolset.Region(faces=faces)
orientation = mdb.models['Model-1'].parts['Blank'].datums[2]
mdb.models['Model-1'].parts['Blank'].MaterialOrientation(region=region, 
    orientationType=SYSTEM, axis=AXIS_3, localCsys=orientation, fieldName='', 
    additionalRotationType=ROTATION_ANGLE, additionalRotationField='', 
    angle=0.0, stackDirection=STACK_3)
#: Specified material orientation has been assigned to the selected regions.
a = mdb.models['Model-1'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    optimizationTasks=OFF, geometricRestrictions=OFF, stopConditions=OFF)
a = mdb.models['Model-1'].rootAssembly
a.DatumCsysByThreePoints(coordSysType=CYLINDRICAL, origin=(0.0, 0.0, 0.0), 
    point1=(1.0, 0.0, 0.0), point2=(0.0, 0.0, -1.0))
p = mdb.models['Model-1'].parts['Blank']
a.Instance(name='Blank-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['Die']
a.Instance(name='Die-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['Holder']
a.Instance(name='Holder-1', part=p, dependent=ON)
p = mdb.models['Model-1'].parts['Punch']
a.Instance(name='Punch-1', part=p, dependent=ON)
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    adaptiveMeshConstraints=ON)
mdb.models['Model-1'].StaticStep(name='Establish-Contact', previous='Initial', 
    matrixSolver=DIRECT, matrixStorage=UNSYMMETRIC, nlgeom=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Establish-Contact')
mdb.models['Model-1'].StaticStep(name='Clamping', previous='Establish-Contact', 
    matrixSolver=DIRECT, matrixStorage=UNSYMMETRIC)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Clamping')
mdb.models['Model-1'].StaticStep(name='Deep-Drawing', previous='Clamping', 
    maxNumInc=500, initialInc=0.01, minInc=1e-06)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Deep-Drawing')
mdb.models['Model-1'].StaticStep(name='Remove-Contact', 
    previous='Deep-Drawing', minInc=1.0)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Remove-Contact')
mdb.models['Model-1'].StaticStep(name='Springback', previous='Remove-Contact', 
    initialInc=0.1, minInc=1e-06, matrixSolver=DIRECT, 
    matrixStorage=UNSYMMETRIC)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Springback')
session.viewports['Viewport: 1'].assemblyDisplay.setValues(interactions=ON, 
    constraints=ON, connectors=ON, engineeringFeatures=ON, 
    adaptiveMeshConstraints=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Establish-Contact')
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Springback')
mdb.models['Model-1'].ContactProperty('ROUGH1')
mdb.models['Model-1'].interactionProperties['ROUGH1'].TangentialBehavior(
    formulation=PENALTY, directionality=ISOTROPIC, slipRateDependency=OFF, 
    pressureDependency=OFF, temperatureDependency=OFF, dependencies=0, table=((
    0.1, ), ), shearStressLimit=None, maximumElasticSlip=FRACTION, 
    fraction=0.005, elasticSlipStiffness=None)
mdb.models['Model-1'].interactionProperties['ROUGH1'].NormalBehavior(
    pressureOverclosure=HARD, allowSeparation=ON, 
    constraintEnforcementMethod=DEFAULT)
#: The interaction property "ROUGH1" has been created.
mdb.models['Model-1'].ContactProperty('ROUGH2')
mdb.models['Model-1'].interactionProperties['ROUGH2'].TangentialBehavior(
    formulation=PENALTY, directionality=ISOTROPIC, slipRateDependency=OFF, 
    pressureDependency=OFF, temperatureDependency=OFF, dependencies=0, table=((
    0.1, ), ), shearStressLimit=None, maximumElasticSlip=FRACTION, 
    fraction=0.005, elasticSlipStiffness=None)
mdb.models['Model-1'].interactionProperties['ROUGH2'].NormalBehavior(
    pressureOverclosure=HARD, allowSeparation=ON, 
    constraintEnforcementMethod=DEFAULT)
#: The interaction property "ROUGH2" has been created.
mdb.models['Model-1'].ContactProperty('ROUGH3')
mdb.models['Model-1'].interactionProperties['ROUGH3'].TangentialBehavior(
    formulation=PENALTY, directionality=ISOTROPIC, slipRateDependency=OFF, 
    pressureDependency=OFF, temperatureDependency=OFF, dependencies=0, table=((
    0.25, ), ), shearStressLimit=None, maximumElasticSlip=FRACTION, 
    fraction=0.005, elasticSlipStiffness=None)
mdb.models['Model-1'].interactionProperties['ROUGH3'].NormalBehavior(
    pressureOverclosure=HARD, allowSeparation=ON, 
    constraintEnforcementMethod=DEFAULT)
#: The interaction property "ROUGH3" has been created.
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.345166, 
    farPlane=0.356101, width=0.0385667, height=0.018766, viewOffsetX=0.0093588, 
    viewOffsetY=-0.00231361)
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['Die-1'].edges
side1Edges1 = s1.getSequenceFromMask(mask=('[#7 ]', ), )
a.Surface(side1Edges=side1Edges1, name='BSURF')
#: The surface 'BSURF' has been created (3 edges).
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.fitView()
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['Holder-1'].edges
side1Edges1 = s1.getSequenceFromMask(mask=('[#7 ]', ), )
a.Surface(side1Edges=side1Edges1, name='DSURF')
#: The surface 'DSURF' has been created (3 edges).
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['Punch-1'].edges
side1Edges1 = s1.getSequenceFromMask(mask=('[#7 ]', ), )
a.Surface(side1Edges=side1Edges1, name='FSURF')
#: The surface 'FSURF' has been created (3 edges).
session.viewports['Viewport: 1'].partDisplay.setValues(sectionAssignments=OFF, 
    engineeringFeatures=OFF)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=ON)
p = mdb.models['Model-1'].parts['Blank']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['Blank']
f, e, d1 = p.faces, p.edges, p.datums
t = p.MakeSketchTransform(sketchPlane=f[0], sketchPlaneSide=SIDE1, origin=(
    0.05, 0.00041, 0.0))
s1 = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.2, 
    gridSpacing=0.005, transform=t)
g, v, d, c = s1.geometry, s1.vertices, s1.dimensions, s1.constraints
s1.sketchOptions.setValues(decimalPlaces=3)
s1.setPrimaryObject(option=SUPERIMPOSE)
p = mdb.models['Model-1'].parts['Blank']
p.projectReferencesOntoSketch(sketch=s1, filter=COPLANAR_EDGES)
s1.Line(point1=(0.0375, 0.0), point2=(0.0375, 0.00082))
s1.VerticalConstraint(entity=g[7], addUndoState=False)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.191598, 
    farPlane=0.208416, width=0.058969, height=0.030081, cameraPosition=(
    0.0729275, 1.29148e-05, 0.200007), cameraTarget=(0.0729275, 1.29148e-05, 
    0))
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.19955, 
    farPlane=0.200464, width=0.0032059, height=0.00163538, cameraPosition=(
    0.0874597, 0.00100405, 0.200007), cameraTarget=(0.0874597, 0.00100405, 0))
s1.delete(objectList=(g[7], ))
session.viewports['Viewport: 1'].view.fitView()
s1.Line(point1=(-0.0125, -0.005), point2=(-0.0125, 0.005))
s1.VerticalConstraint(entity=g[8], addUndoState=False)
s1.delete(objectList=(g[8], ))
s1.Line(point1=(0.0375, -0.005), point2=(0.0375, 0.005))
s1.VerticalConstraint(entity=g[9], addUndoState=False)
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
pickedFaces = f.getSequenceFromMask(mask=('[#1 ]', ), )
e1, d2 = p.edges, p.datums
p.PartitionFaceBySketch(faces=pickedFaces, sketch=s1)
s1.unsetPrimaryObject()
del mdb.models['Model-1'].sketches['__profile__']
p = mdb.models['Model-1'].parts['Blank']
f1, e, d1 = p.faces, p.edges, p.datums
t = p.MakeSketchTransform(sketchPlane=f1[0], sketchPlaneSide=SIDE1, origin=(
    0.09375, 0.00041, 0.0))
s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__', sheetSize=0.2, 
    gridSpacing=0.005, transform=t)
g, v, d, c = s.geometry, s.vertices, s.dimensions, s.constraints
s.sketchOptions.setValues(decimalPlaces=3)
s.setPrimaryObject(option=SUPERIMPOSE)
p = mdb.models['Model-1'].parts['Blank']
p.projectReferencesOntoSketch(sketch=s, filter=COPLANAR_EDGES)
session.viewports['Viewport: 1'].view.fitView()
s.unsetPrimaryObject()
del mdb.models['Model-1'].sketches['__profile__']
session.viewports['Viewport: 1'].partDisplay.setValues(mesh=ON)
session.viewports['Viewport: 1'].partDisplay.meshOptions.setValues(
    meshTechnique=ON)
session.viewports['Viewport: 1'].partDisplay.geometryOptions.setValues(
    referenceRepresentation=OFF)
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
pickedRegions = f.getSequenceFromMask(mask=('[#3 ]', ), )
p.setMeshControls(regions=pickedRegions, elemShape=QUAD, technique=STRUCTURED)
elemType1 = mesh.ElemType(elemCode=CAX4R, elemLibrary=STANDARD)
elemType2 = mesh.ElemType(elemCode=CAX3, elemLibrary=STANDARD)
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
faces = f.getSequenceFromMask(mask=('[#3 ]', ), )
pickedRegions =(faces, )
p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2))
p = mdb.models['Model-1'].parts['Blank']
e = p.edges
pickedEdges = e.getSequenceFromMask(mask=('[#50 ]', ), )
p.seedEdgeByNumber(edges=pickedEdges, number=4, constraint=FINER)
p = mdb.models['Model-1'].parts['Blank']
e = p.edges
pickedEdges = e.getSequenceFromMask(mask=('[#a ]', ), )
p.seedEdgeByNumber(edges=pickedEdges, number=4, constraint=FINER)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.198611, 
    farPlane=0.201408, width=0.0100844, height=0.00492345, 
    viewOffsetX=-0.0481429, viewOffsetY=-0.00057147)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.197638, 
    farPlane=0.202381, width=0.0170162, height=0.00830768, 
    viewOffsetX=0.0432822, viewOffsetY=-0.00153104)
p = mdb.models['Model-1'].parts['Blank']
e = p.edges
pickedEdges = e.getSequenceFromMask(mask=('[#25 ]', ), )
p.seedEdgeByNumber(edges=pickedEdges, number=4, constraint=FINER)
session.viewports['Viewport: 1'].view.fitView()
p = mdb.models['Model-1'].parts['Blank']
p.generateMesh()
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.197962, 
    farPlane=0.202057, width=0.0147182, height=0.00718576, 
    viewOffsetX=0.0379339, viewOffsetY=0.000131446)
a1 = mdb.models['Model-1'].rootAssembly
a1.regenerate()
a = mdb.models['Model-1'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=ON, bcs=ON, 
    predefinedFields=ON, interactions=OFF, constraints=OFF, 
    engineeringFeatures=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Initial')
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.347471, 
    farPlane=0.353796, width=0.0224563, height=0.0109269, 
    viewOffsetX=-0.0433638, viewOffsetY=0.000388178)
a = mdb.models['Model-1'].rootAssembly
e1 = a.instances['Blank-1'].edges
edges1 = e1.getSequenceFromMask(mask=('[#20 ]', ), )
region = a.Set(edges=edges1, name='Set-1')
mdb.models['Model-1'].XsymmBC(name='BC-Blank-Symmetry', 
    createStepName='Initial', region=region, localCsys=None)
session.viewports['Viewport: 1'].view.fitView()
a = mdb.models['Model-1'].rootAssembly
r1 = a.instances['Die-1'].referencePoints
refPoints1=(r1[2], )
region = a.Set(referencePoints=refPoints1, name='Set-2')
mdb.models['Model-1'].EncastreBC(name='BC-Die-Fixed', createStepName='Initial', 
    region=region, localCsys=None)
a = mdb.models['Model-1'].rootAssembly
r1 = a.instances['Punch-1'].referencePoints
refPoints1=(r1[2], )
region = a.Set(referencePoints=refPoints1, name='Set-3')
mdb.models['Model-1'].DisplacementBC(name='BC-Punch', createStepName='Initial', 
    region=region, u1=SET, u2=SET, ur3=SET, amplitude=UNSET, 
    distributionType=UNIFORM, fieldName='', localCsys=None)
a = mdb.models['Model-1'].rootAssembly
r1 = a.instances['Holder-1'].referencePoints
refPoints1=(r1[2], )
region = a.Set(referencePoints=refPoints1, name='Set-4')
mdb.models['Model-1'].DisplacementBC(name='BC-Holder', 
    createStepName='Initial', region=region, u1=SET, u2=SET, ur3=SET, 
    amplitude=UNSET, distributionType=UNIFORM, fieldName='', localCsys=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Establish-Contact')
mdb.models['Model-1'].boundaryConditions['BC-Holder'].setValuesInStep(
    stepName='Establish-Contact', u2=-1e-05)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Clamping')
mdb.models['Model-1'].boundaryConditions['BC-Holder'].setValuesInStep(
    stepName='Clamping', u2=FREED)
a = mdb.models['Model-1'].rootAssembly
r1 = a.instances['Holder-1'].referencePoints
refPoints1=(r1[2], )
region = a.Set(referencePoints=refPoints1, name='Set-5')
mdb.models['Model-1'].ConcentratedForce(name='Load-Holder', 
    createStepName='Clamping', region=region, cf2=-100000.0, 
    distributionType=UNIFORM, field='', localCsys=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Deep-Drawing')
mdb.models['Model-1'].boundaryConditions['BC-Punch'].setValuesInStep(
    stepName='Deep-Drawing', u2=-0.06)
mdb.models['Model-1'].loads['Load-Holder'].deactivate('Remove-Contact')
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Remove-Contact')
a = mdb.models['Model-1'].rootAssembly
r1 = a.instances['Holder-1'].referencePoints
refPoints1=(r1[2], )
region = a.Set(referencePoints=refPoints1, name='Set-6')
mdb.models['Model-1'].DisplacementBC(name='BC-Holder-Fix-U2', 
    createStepName='Remove-Contact', region=region, u1=UNSET, u2=SET, 
    ur3=UNSET, amplitude=UNSET, fixed=ON, distributionType=UNIFORM, 
    fieldName='', localCsys=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=OFF, bcs=OFF, 
    predefinedFields=OFF, interactions=ON, constraints=ON, 
    engineeringFeatures=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Establish-Contact')
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.348198, 
    farPlane=0.353069, width=0.0173301, height=0.00843255, 
    viewOffsetX=-0.0250898, viewOffsetY=0.00142629)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.330676, 
    farPlane=0.370592, width=0.127598, height=0.0620875, 
    viewOffsetX=-0.0133466, viewOffsetY=-0.00336224)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.347429, 
    farPlane=0.353838, width=0.0234863, height=0.0114281, 
    viewOffsetX=0.0338488, viewOffsetY=0.00125568)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.350193, 
    farPlane=0.351074, width=0.00311541, height=0.00151591, 
    viewOffsetX=0.0380669, viewOffsetY=0.000201305)
session.viewports['Viewport: 1'].assemblyDisplay.hideInstances(instances=(
    'Die-1', ))
a = mdb.models['Model-1'].rootAssembly
region1=a.surfaces['DSURF']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['Blank-1'].edges
side1Edges1 = s1.getSequenceFromMask(mask=('[#42 ]', ), )
region2=a.Surface(side1Edges=side1Edges1, name='s_Surf-4')
mdb.models['Model-1'].SurfaceToSurfaceContactStd(name='Int-Die', 
    createStepName='Establish-Contact', main=region1, secondary=region2, 
    sliding=FINITE, thickness=ON, interactionProperty='ROUGH1', 
    adjustMethod=NONE, initialClearance=OMIT, datumAxis=None, 
    clearanceRegion=None)
#: The interaction "Int-Die" has been created.
session.viewports['Viewport: 1'].assemblyDisplay.showInstances(instances=(
    'Die-1', ))
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].assemblyDisplay.hideInstances(instances=(
    'Holder-1', ))
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.343073, 
    farPlane=0.358194, width=0.0530089, height=0.0257933, 
    viewOffsetX=0.0166927, viewOffsetY=0.000511018)
a = mdb.models['Model-1'].rootAssembly
region1=a.surfaces['BSURF']
a = mdb.models['Model-1'].rootAssembly
s1 = a.instances['Blank-1'].edges
side1Edges1 = s1.getSequenceFromMask(mask=('[#18 ]', ), )
region2=a.Surface(side1Edges=side1Edges1, name='s_Surf-5')
mdb.models['Model-1'].SurfaceToSurfaceContactStd(name='Int-Holder', 
    createStepName='Establish-Contact', main=region1, secondary=region2, 
    sliding=FINITE, thickness=ON, interactionProperty='ROUGH2', 
    adjustMethod=NONE, initialClearance=OMIT, datumAxis=None, 
    clearanceRegion=None)
#: The interaction "Int-Holder" has been created.
session.viewports['Viewport: 1'].assemblyDisplay.showInstances(instances=(
    'Holder-1', ))
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].assemblyDisplay.hideInstances(instances=(
    'Punch-1', ))
a = mdb.models['Model-1'].rootAssembly
region1=a.surfaces['FSURF']
a = mdb.models['Model-1'].rootAssembly
region2=a.surfaces['s_Surf-5']
mdb.models['Model-1'].SurfaceToSurfaceContactStd(name='Int-Punch', 
    createStepName='Establish-Contact', main=region1, secondary=region2, 
    sliding=FINITE, thickness=ON, interactionProperty='ROUGH3', 
    adjustMethod=NONE, initialClearance=OMIT, datumAxis=None, 
    clearanceRegion=None)
#: The interaction "Int-Punch" has been created.
mdb.models['Model-1'].interactions['Int-Die'].deactivate('Remove-Contact')
mdb.models['Model-1'].interactions['Int-Holder'].deactivate('Remove-Contact')
mdb.models['Model-1'].interactions['Int-Punch'].deactivate('Remove-Contact')
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=ON, bcs=ON, 
    predefinedFields=ON, interactions=OFF, constraints=OFF, 
    engineeringFeatures=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Remove-Contact')
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.347189, 
    farPlane=0.354079, width=0.0244447, height=0.0118944, 
    viewOffsetX=-0.0448759, viewOffsetY=0.00116359)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.350224, 
    farPlane=0.351043, width=0.00289598, height=0.00140914, 
    viewOffsetX=-0.0493711, viewOffsetY=0.000396666)
a = mdb.models['Model-1'].rootAssembly
v1 = a.instances['Blank-1'].vertices
verts1 = v1.getSequenceFromMask(mask=('[#20 ]', ), )
region = a.Set(vertices=verts1, name='Set-7')
mdb.models['Model-1'].DisplacementBC(name='BC-Blank-Fix-U2', 
    createStepName='Remove-Contact', region=region, u1=UNSET, u2=SET, 
    ur3=UNSET, amplitude=UNSET, fixed=ON, distributionType=UNIFORM, 
    fieldName='', localCsys=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(loads=OFF, bcs=OFF, 
    predefinedFields=OFF, connectors=OFF, adaptiveMeshConstraints=ON)
session.viewports['Viewport: 1'].view.fitView()
session.viewports['Viewport: 1'].assemblyDisplay.setValues(step='Deep-Drawing')
regionDef=mdb.models['Model-1'].rootAssembly.sets['Set-3']
mdb.models['Model-1'].HistoryOutputRequest(name='H-Output-Punch', 
    createStepName='Deep-Drawing', variables=('U2', 'RF2'), region=regionDef, 
    sectionPoints=DEFAULT, rebar=EXCLUDE)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    adaptiveMeshConstraints=OFF)
mdb.Job(name='Deep-Drawing-CAX4R', model='Model-1', description='', 
    type=ANALYSIS, atTime=None, waitMinutes=0, waitHours=0, queue=None, 
    memory=80, memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True, 
    explicitPrecision=SINGLE, nodalOutputPrecision=FULL, echoPrint=OFF, 
    modelPrint=OFF, contactPrint=OFF, historyPrint=OFF, userSubroutine='', 
    scratch='', resultsFormat=ODB, numThreadsPerMpiProcess=1, 
    multiprocessingMode=DEFAULT, numCpus=1, numGPUs=0)
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF, 
    datacheckJob=True)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
session.viewports['Viewport: 1'].assemblyDisplay.showInstances(instances=(
    'Punch-1', ))
#: Error in job Deep-Drawing-CAX4R: 32 elements have missing property definitions. The elements have been identified in element set ErrElemMissingSection.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor aborted due to errors.
#: Error in job Deep-Drawing-CAX4R: Analysis Input File Processor exited with an error - Please see the  Deep-Drawing-CAX4R.dat file for possible error messages if the file exists.
#: Job Deep-Drawing-CAX4R aborted due to errors.
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF, 
    datacheckJob=True)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Error in job Deep-Drawing-CAX4R: 32 elements have missing property definitions. The elements have been identified in element set ErrElemMissingSection.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor aborted due to errors.
#: Error in job Deep-Drawing-CAX4R: Analysis Input File Processor exited with an error - Please see the  Deep-Drawing-CAX4R.dat file for possible error messages if the file exists.
#: Job Deep-Drawing-CAX4R aborted due to errors.
session.viewports['Viewport: 1'].partDisplay.setValues(sectionAssignments=ON, 
    engineeringFeatures=ON, mesh=OFF)
session.viewports['Viewport: 1'].partDisplay.meshOptions.setValues(
    meshTechnique=OFF)
p = mdb.models['Model-1'].parts['Blank']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
faces = f.getSequenceFromMask(mask=('[#3 ]', ), )
region = p.Set(faces=faces, name='Set-7')
p = mdb.models['Model-1'].parts['Blank']
p.SectionAssignment(region=region, sectionName='Section-Blank', offset=0.0, 
    offsetType=MIDDLE_SURFACE, offsetField='', 
    thicknessAssignment=FROM_SECTION)
session.viewports['Viewport: 1'].view.fitView()
a1 = mdb.models['Model-1'].rootAssembly
a1.regenerate()
a = mdb.models['Model-1'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF, 
    datacheckJob=True)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Job Deep-Drawing-CAX4R: Abaqus/Standard completed successfully.
#: Job Deep-Drawing-CAX4R completed successfully. 
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Error in job Deep-Drawing-CAX4R: Too many attempts made for this increment
#: Job Deep-Drawing-CAX4R: Abaqus/Standard aborted due to errors.
#: Error in job Deep-Drawing-CAX4R: Abaqus/Standard Analysis exited with an error - Please see the  message file for possible error messages if the file exists.
#: Job Deep-Drawing-CAX4R aborted due to errors.
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF, 
    datacheckJob=True)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Job Deep-Drawing-CAX4R: Abaqus/Standard completed successfully.
#: Job Deep-Drawing-CAX4R completed successfully. 
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Error in job Deep-Drawing-CAX4R: Too many attempts made for this increment
#: Job Deep-Drawing-CAX4R: Abaqus/Standard aborted due to errors.
#: Error in job Deep-Drawing-CAX4R: Abaqus/Standard Analysis exited with an error - Please see the  message file for possible error messages if the file exists.
#: Job Deep-Drawing-CAX4R aborted due to errors.
session.viewports['Viewport: 1'].assemblyDisplay.setValues(interactions=ON, 
    constraints=ON, connectors=ON, engineeringFeatures=ON)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(
    step='Establish-Contact')
a = mdb.models['Model-1'].rootAssembly
region1=a.surfaces['BSURF']
mdb.models['Model-1'].interactions['Int-Die'].setValues(main=region1, 
    initialClearance=OMIT, adjustMethod=NONE, sliding=FINITE, 
    enforcement=SURFACE_TO_SURFACE, thickness=ON, contactTracking=TWO_CONFIG, 
    bondingSet=None)
a = mdb.models['Model-1'].rootAssembly
region1=a.surfaces['DSURF']
mdb.models['Model-1'].interactions['Int-Holder'].setValues(main=region1, 
    initialClearance=OMIT, adjustMethod=NONE, sliding=FINITE, 
    enforcement=SURFACE_TO_SURFACE, thickness=ON, contactTracking=TWO_CONFIG, 
    bondingSet=None)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(interactions=OFF, 
    constraints=OFF, connectors=OFF, engineeringFeatures=OFF)
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Error in job Deep-Drawing-CAX4R: Time increment required is less than the minimum specified
#: Error in job Deep-Drawing-CAX4R: THE ANALYSIS HAS BEEN TERMINATED DUE TO PREVIOUS ERRORS. ALL OUTPUT REQUESTS HAVE BEEN WRITTEN FOR THE LAST CONVERGED INCREMENT.
#: Job Deep-Drawing-CAX4R: Abaqus/Standard aborted due to errors.
#: Error in job Deep-Drawing-CAX4R: Abaqus/Standard Analysis exited with an error - Please see the  message file for possible error messages if the file exists.
#: Job Deep-Drawing-CAX4R aborted due to errors.
session.viewports['Viewport: 1'].assemblyDisplay.setValues(mesh=ON)
session.viewports['Viewport: 1'].assemblyDisplay.meshOptions.setValues(
    meshTechnique=ON)
p = mdb.models['Model-1'].parts['Blank']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
session.viewports['Viewport: 1'].partDisplay.setValues(sectionAssignments=OFF, 
    engineeringFeatures=OFF, mesh=ON)
session.viewports['Viewport: 1'].partDisplay.meshOptions.setValues(
    meshTechnique=ON)
p = mdb.models['Model-1'].parts['Blank']
p.deleteMesh()
p = mdb.models['Model-1'].parts['Blank']
e = p.edges
pickedEdges = e.getSequenceFromMask(mask=('[#5a ]', ), )
p.seedEdgeByNumber(edges=pickedEdges, number=400, constraint=FINER)
elemType1 = mesh.ElemType(elemCode=CAX4R, elemLibrary=STANDARD, 
    secondOrderAccuracy=OFF, hourglassControl=DEFAULT, 
    distortionControl=DEFAULT)
elemType2 = mesh.ElemType(elemCode=CAX3, elemLibrary=STANDARD)
p = mdb.models['Model-1'].parts['Blank']
f = p.faces
faces = f.getSequenceFromMask(mask=('[#3 ]', ), )
pickedRegions =(faces, )
p.setElementType(regions=pickedRegions, elemTypes=(elemType1, elemType2))
p = mdb.models['Model-1'].parts['Blank']
p.generateMesh()
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.196094, 
    farPlane=0.203925, width=0.027879, height=0.0136111, viewOffsetX=0.0345024, 
    viewOffsetY=0.00160588)
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
a1 = mdb.models['Model-1'].rootAssembly
a1.regenerate()
a = mdb.models['Model-1'].rootAssembly
session.viewports['Viewport: 1'].setValues(displayedObject=a)
session.viewports['Viewport: 1'].assemblyDisplay.setValues(mesh=OFF)
session.viewports['Viewport: 1'].assemblyDisplay.meshOptions.setValues(
    meshTechnique=OFF)
mdb.jobs['Deep-Drawing-CAX4R'].submit(consistencyChecking=OFF)
#: The job input file "Deep-Drawing-CAX4R.inp" has been submitted for analysis.
#: Job Deep-Drawing-CAX4R: Analysis Input File Processor completed successfully.
#: Job Deep-Drawing-CAX4R: Abaqus/Standard completed successfully.
#: Job Deep-Drawing-CAX4R completed successfully. 
o3 = session.openOdb(name='C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb')
#: Model: C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     4
#: Number of Meshes:             4
#: Number of Element Sets:       3
#: Number of Node Sets:          12
#: Number of Steps:              5
session.viewports['Viewport: 1'].setValues(displayedObject=o3)
session.viewports['Viewport: 1'].makeCurrent()
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=2, frame=309)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=2, frame=309)
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='UR3', outputPosition=NODAL, )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL, refinement=(INVARIANT, 
    'Magnitude'), )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL, refinement=(COMPONENT, 'U2'), )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='PEEQ', outputPosition=INTEGRATION_POINT, )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='LE', outputPosition=INTEGRATION_POINT, refinement=(
    INVARIANT, 'Max. In-Plane Principal'), )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='LE', outputPosition=INTEGRATION_POINT, refinement=(
    COMPONENT, 'LE22'), )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='COPEN', outputPosition=ELEMENT_NODAL, )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='CPRESS', outputPosition=ELEMENT_NODAL, )
session.viewports['Viewport: 1'].odbDisplay.commonOptions.setValues(
    visibleEdges=NONE, deformationScaling=UNIFORM)
session.viewports['Viewport: 1'].odbDisplay.basicOptions.setValues(
    sweepElem=ON, sweepEndAngleElem=270, numSweepSegmentsElem=90)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.296472, 
    farPlane=0.574729, width=0.211076, height=0.102706, cameraPosition=(
    -0.0266076, 0.165681, 0.402344), cameraUpVector=(0.246552, 0.911754, 
    -0.328506), cameraTarget=(0.05, 1.11759e-08, -2.79397e-09))
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.303051, 
    farPlane=0.56815, width=0.21576, height=0.104985, cameraPosition=(
    -0.0266076, 0.165681, 0.402344), cameraUpVector=(-0.853948, -0.517886, 
    0.0506658), cameraTarget=(0.05, 9.31323e-09, -1.86265e-09))
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.294883, 
    farPlane=0.569639, width=0.209945, height=0.102155, cameraPosition=(
    -0.0535454, 0.360177, 0.231919), cameraUpVector=(-0.214725, 0.477289, 
    -0.852108), cameraTarget=(0.0503842, -0.0027743, 0.00243096))
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.295628, 
    farPlane=0.568894, width=0.210475, height=0.102414, viewOffsetX=-0.0206418, 
    viewOffsetY=0.0100822)
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL, refinement=(INVARIANT, 
    'Magnitude'), )
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.290442, 
    farPlane=0.574081, width=0.242568, height=0.11803, viewOffsetX=-0.0202797, 
    viewOffsetY=0.00990532)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.285547, 
    farPlane=0.578975, width=0.276489, height=0.134535, viewOffsetX=-0.0199379, 
    viewOffsetY=0.00973839)
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='S', outputPosition=INTEGRATION_POINT, refinement=(INVARIANT, 
    'Mises'), )
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.293812, 
    farPlane=0.57032, width=0.284492, height=0.138429, cameraPosition=(
    0.0807031, 0.309052, 0.296738), cameraUpVector=(-0.35551, 0.667333, 
    -0.654431), cameraTarget=(0.049045, -0.00798083, -0.00934683), 
    viewOffsetX=-0.020515, viewOffsetY=0.0100203)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.285391, 
    farPlane=0.578688, width=0.276338, height=0.134461, cameraPosition=(
    0.120645, 0.287039, 0.307008), cameraUpVector=(-0.364795, 0.722622, 
    -0.587148), cameraTarget=(0.0478041, -0.00931727, -0.0124713), 
    viewOffsetX=-0.019927, viewOffsetY=0.0097331)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.288317, 
    farPlane=0.575762, width=0.265598, height=0.129236, viewOffsetX=-0.0201313, 
    viewOffsetY=0.00983288)
session.viewports['Viewport: 1'].view.setValues(nearPlane=0.288116, 
    farPlane=0.575963, width=0.265412, height=0.129146, 
    viewOffsetX=-0.00476647, viewOffsetY=-0.00801797)
leaf = dgo.LeafFromPartInstance(partInstanceName=("BLANK-1", ))
session.viewports['Viewport: 1'].odbDisplay.displayGroup.replace(leaf=leaf)
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='PEEQ', outputPosition=INTEGRATION_POINT, )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='U', outputPosition=NODAL, refinement=(INVARIANT, 
    'Magnitude'), )
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='CPRESS', outputPosition=ELEMENT_NODAL, )
odb = session.odbs['C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb']
xy0 = session.XYDataFromHistory(name='RF2 PI: PUNCH-1 N: 1 NSET SET-3-1', 
    odb=odb, 
    outputVariableName='Reaction force: RF2 PI: PUNCH-1 Node 1 in NSET SET-3', 
    steps=('Deep-Drawing', ), __linkedVpName__='Viewport: 1')
c0 = session.Curve(xyData=xy0)
xy1 = session.XYDataFromHistory(name='U2 PI: PUNCH-1 N: 1 NSET SET-3-1', 
    odb=odb, 
    outputVariableName='Spatial displacement: U2 PI: PUNCH-1 Node 1 in NSET SET-3', 
    steps=('Deep-Drawing', ), __linkedVpName__='Viewport: 1')
c1 = session.Curve(xyData=xy1)
xyp = session.XYPlot('XYPlot-1')
chartName = xyp.charts.keys()[0]
chart = xyp.charts[chartName]
chart.setValues(curvesToPlot=(c0, c1, ), )
session.charts[chartName].autoColor(lines=True, symbols=True)
session.viewports['Viewport: 1'].setValues(displayedObject=xyp)
xy1 = session.xyDataObjects['U2 PI: PUNCH-1 N: 1 NSET SET-3-1']
xy2 = session.xyDataObjects['RF2 PI: PUNCH-1 N: 1 NSET SET-3-1']
xy3 = combine(-xy1, -xy2)
xyp = session.xyPlots['XYPlot-1']
chartName = xyp.charts.keys()[0]
chart = xyp.charts[chartName]
c1 = session.Curve(xyData=xy3)
chart.setValues(curvesToPlot=(c1, ), )
session.charts[chartName].autoColor(lines=True, symbols=True)
xy1 = session.xyDataObjects['U2 PI: PUNCH-1 N: 1 NSET SET-3-1']
xy2 = session.xyDataObjects['RF2 PI: PUNCH-1 N: 1 NSET SET-3-1']
xy3 = combine(-xy1, -xy2)
xy3.setValues(
    sourceDescription='combine(-"U2 PI: PUNCH-1 N: 1 NSET SET-3-1",-"RF2 PI: PUNCH-1 N: 1 NSET SET-3-1")')
tmpName = xy3.name
session.xyDataObjects.changeKey(tmpName, 'F-U')
x0 = session.xyDataObjects['F-U']
session.writeXYReport(fileName='abaqus.rpt', xyData=(x0, ))
x0 = session.xyDataObjects['F-U']
session.writeXYReport(
    fileName='C:\\temp\\Deep_Drawing\\Punch_Force_Displacement.rpt', xyData=(
    x0, ))
x0 = session.xyDataObjects['F-U']
session.writeXYReport(
    fileName='C:\\temp\\Deep_Drawing\\Punch_Force_Displacement.rpt', xyData=(
    x0, ))
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=4, frame=6)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=4, frame=6)
session.viewports['Viewport: 1'].odbDisplay.setFrame(step=4, frame=6)
odb = session.odbs['C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb']
session.viewports['Viewport: 1'].setValues(displayedObject=odb)
session.viewports['Viewport: 1'].odbDisplay.display.setValues(plotState=(
    CONTOURS_ON_DEF, ))
session.viewports['Viewport: 1'].odbDisplay.setPrimaryVariable(
    variableLabel='S', outputPosition=INTEGRATION_POINT, refinement=(INVARIANT, 
    'Mises'), )
cliCommand("""exec(""\"
import numpy as np

odb = session.odbs[
    'C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb'
]

inst = odb.rootAssembly.instances['BLANK-1']

fDD = odb.steps['Deep-Drawing'].frames[-1]
fSB = odb.steps['Springback'].frames[-1]

uDD = fDD.fieldOutputs['U'].getSubset(region=inst)
uSB = fSB.fieldOutputs['U'].getSubset(region=inst)

def getData(v):
    try:
        return np.array(v.dataDouble)
    except:
        return np.array(v.data)

dDD = {}
dSB = {}

for v in uDD.values:
    dDD[v.nodeLabel] = getData(v)

for v in uSB.values:
    dSB[v.nodeLabel] = getData(v)

rows = []

for node in inst.nodes:
    n = node.label
    du = dSB[n] - dDD[n]

    rows.append([
        n,
        node.coordinates[0],
        node.coordinates[1],
        du[0]*1000.0,
        du[1]*1000.0,
        np.linalg.norm(du)*1000.0
    ])

a = np.array(rows)

print('====================================')
print('SPRINGBACK RESULTS')
print('====================================')
print('Max radial recovery (mm):', np.max(np.abs(a[:,3])))
print('Max axial recovery (mm):', np.max(np.abs(a[:,4])))
print('Max total recovery (mm):', np.max(a[:,5]))
print('Mean recovery (mm):', np.mean(a[:,5]))

np.savetxt(
    'C:/temp/Deep_Drawing/Springback_Results.csv',
    a,
    delimiter=',',
    header='Node,R0,Z0,DeltaUr_mm,DeltaUz_mm,DeltaU_mm',
    comments=''
)

print('CSV saved successfully')
\"\"\")""")
#: ====================================
#: SPRINGBACK RESULTS
#: ====================================
#: Max radial recovery (mm): 0.12494036408736142
#: Max axial recovery (mm): 0.25003493576267394
#: Max total recovery (mm): 0.2716823904047719
#: Mean recovery (mm): 0.14049707699224692
#: CSV saved successfully
cliCommand("""exec(""\"
import numpy as np
import os
import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt

folder = r'C:/temp/Deep_Drawing'

odb = session.odbs[
    'C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb'
]

inst = odb.rootAssembly.instances['BLANK-1']

fDD = odb.steps['Deep-Drawing'].frames[-1]
fSB = odb.steps['Springback'].frames[-1]

def getData(v):
    try:
        return np.array(v.dataDouble)
    except:
        return np.array(v.data)

uDD = {}
uSB = {}

for v in fDD.fieldOutputs['U'].getSubset(region=inst).values:
    uDD[v.nodeLabel] = getData(v)

for v in fSB.fieldOutputs['U'].getSubset(region=inst).values:
    uSB[v.nodeLabel] = getData(v)

# Initial upper surface

ymax = max([n.coordinates[1] for n in inst.nodes])

nodes = [
    n for n in inst.nodes
    if abs(n.coordinates[1]-ymax) < 1e-8
]

nodes.sort(key=lambda n: n.coordinates[0])

DD = []
SB = []
R0 = []

for n in nodes:

    x0 = np.array(n.coordinates[:2])

    DD.append((x0 + uDD[n.label][:2])*1000.0)
    SB.append((x0 + uSB[n.label][:2])*1000.0)

    R0.append(x0[0]*1000.0)

DD = np.array(DD)
SB = np.array(SB)
R0 = np.array(R0)

DU = SB-DD

# Publication style

plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 12,
    'axes.linewidth': 1.1,
    'figure.facecolor': 'white',
    'savefig.facecolor': 'white'
})

# Figure 1: Actual profiles

plt.figure(figsize=(7,6))

plt.plot(
    DD[:,0], DD[:,1],
    'k-', linewidth=2,
    label='End of deep drawing'
)

plt.plot(
    SB[:,0], SB[:,1],
    'r--', linewidth=1.8,
    label='After springback'
)

plt.xlabel('Radial coordinate (mm)')
plt.ylabel('Axial coordinate (mm)')
plt.axis('equal')
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    folder+'/01_Springback_Profiles.png',
    dpi=300
)

plt.savefig(folder+'/01_Springback_Profiles.pdf')
plt.close()

# Figure 2: Amplified springback

factor = 20.0

SBamp = DD + factor*DU

plt.figure(figsize=(7,6))

plt.plot(
    DD[:,0], DD[:,1],
    'k-', linewidth=2,
    label='End of deep drawing'
)

plt.plot(
    SBamp[:,0], SBamp[:,1],
    'r--', linewidth=1.8,
    label='Springback amplified x20'
)

plt.xlabel('Radial coordinate (mm)')
plt.ylabel('Axial coordinate (mm)')
plt.axis('equal')
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    folder+'/02_Springback_Amplified.png',
    dpi=300
)

plt.savefig(folder+'/02_Springback_Amplified.pdf')
plt.close()

# Figure 3: Springback distribution

plt.figure(figsize=(8,5))

plt.plot(
    R0, DU[:,0],
    'b-', linewidth=1.8,
    label='Radial recovery'
)

plt.plot(
    R0, DU[:,1],
    'r-', linewidth=1.8,
    label='Axial recovery'
)

plt.plot(
    R0, np.linalg.norm(DU,axis=1),
    'k--', linewidth=2,
    label='Total recovery'
)

plt.axhline(0,color='gray',linewidth=0.8)

plt.xlabel('Initial radial coordinate (mm)')
plt.ylabel('Springback displacement (mm)')
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    folder+'/03_Springback_Distribution.png',
    dpi=300
)

plt.savefig(folder+'/03_Springback_Distribution.pdf')
plt.close('all')

print('====================================')
print('SPRINGBACK PLOTS COMPLETED')
print('Number of surface nodes:',len(nodes))
print('Amplification factor:',factor)
print('Figures saved in:',folder)
print('====================================')
\"\"\")""")
#: ====================================
#: SPRINGBACK PLOTS COMPLETED
#: Number of surface nodes: 801
#: Amplification factor: 20.0
#: Figures saved in: C:/temp/Deep_Drawing
#: ====================================
cliCommand("""exec(""\"
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

folder = r'C:/temp/Deep_Drawing'

odb = session.odbs[
    'C:/temp/Deep_Drawing/Deep-Drawing-CAX4R.odb'
]

inst = odb.rootAssembly.instances['BLANK-1']

fDD = odb.steps['Deep-Drawing'].frames[-1]
fSB = odb.steps['Springback'].frames[-1]

def getData(v):
    try:
        return np.array(v.dataDouble)
    except:
        return np.array(v.data)

uDD = {}
uSB = {}

for v in fDD.fieldOutputs['U'].getSubset(region=inst).values:
    uDD[v.nodeLabel] = getData(v)

for v in fSB.fieldOutputs['U'].getSubset(region=inst).values:
    uSB[v.nodeLabel] = getData(v)

# Initial thickness

ymax = max([n.coordinates[1] for n in inst.nodes])
ymin = min([n.coordinates[1] for n in inst.nodes])

t0 = ymax-ymin
tol = 1e-8

top = [
    n for n in inst.nodes
    if abs(n.coordinates[1]-ymax)<tol
]

bottom = [
    n for n in inst.nodes
    if abs(n.coordinates[1]-ymin)<tol
]

top.sort(key=lambda n:n.coordinates[0])
bottom.sort(key=lambda n:n.coordinates[0])

rows = []
unmatched = 0

for nt in top:

    r0 = nt.coordinates[0]

    nb = min(
        bottom,
        key=lambda n:abs(n.coordinates[0]-r0)
    )

    if abs(nb.coordinates[0]-r0)>tol:
        unmatched += 1
        continue

    xt = np.array(nt.coordinates[:2])
    xb = np.array(nb.coordinates[:2])

    xtDD = xt + uDD[nt.label][:2]
    xbDD = xb + uDD[nb.label][:2]

    xtSB = xt + uSB[nt.label][:2]
    xbSB = xb + uSB[nb.label][:2]

    tDD = np.linalg.norm(xtDD-xbDD)
    tSB = np.linalg.norm(xtSB-xbSB)

    thinDD = 100.0*(t0-tDD)/t0
    thinSB = 100.0*(t0-tSB)/t0

    rows.append([
        r0*1000.0,
        tDD*1000.0,
        tSB*1000.0,
        thinDD,
        thinSB
    ])

if len(rows)==0:
    raise ValueError('No matching surface nodes')

a = np.array(rows)

# Export CSV

np.savetxt(
    folder+'/Thickness_Results.csv',
    a,
    delimiter=',',
    header='R0_mm,tDD_mm,tSB_mm,ThinningDD_pct,ThinningSB_pct',
    comments=''
)

plt.rcParams.update({
    'font.family':'serif',
    'font.size':12,
    'axes.linewidth':1.1,
    'figure.facecolor':'white'
})

# Figure 1: Thickness distribution

plt.figure(figsize=(8,5))

plt.plot(
    a[:,0],a[:,1],
    'k-',linewidth=2,
    label='End of deep drawing'
)

plt.plot(
    a[:,0],a[:,2],
    'r--',linewidth=1.8,
    label='After springback'
)

plt.axhline(
    t0*1000.0,
    color='gray',
    linestyle=':',
    label='Initial thickness'
)

plt.xlabel('Initial radial coordinate (mm)')
plt.ylabel('Thickness (mm)')
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    folder+'/04_Thickness_Distribution.png',
    dpi=300
)

plt.savefig(folder+'/04_Thickness_Distribution.pdf')
plt.close()

# Figure 2: Thinning distribution

plt.figure(figsize=(8,5))

plt.plot(
    a[:,0],a[:,3],
    'k-',linewidth=2,
    label='End of deep drawing'
)

plt.plot(
    a[:,0],a[:,4],
    'r--',linewidth=1.8,
    label='After springback'
)

plt.axhline(0,color='gray',linewidth=0.8)

plt.xlabel('Initial radial coordinate (mm)')
plt.ylabel('Thinning (%)')
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    folder+'/05_Thinning_Distribution.png',
    dpi=300
)

plt.savefig(folder+'/05_Thinning_Distribution.pdf')
plt.close('all')

# Numerical results

iDD = np.argmax(a[:,3])
iSB = np.argmax(a[:,4])

print('====================================')
print('THICKNESS AND THINNING RESULTS')
print('====================================')
print('Initial thickness (mm):',t0*1000.0)
print('Number of node pairs:',len(rows))
print('Unmatched nodes:',unmatched)

print('--- Deep Drawing ---')
print('Minimum thickness (mm):',np.min(a[:,1]))
print('Maximum thickness (mm):',np.max(a[:,1]))
print('Maximum thinning (%):',a[iDD,3])
print('Location R0 (mm):',a[iDD,0])

print('--- Springback ---')
print('Minimum thickness (mm):',np.min(a[:,2]))
print('Maximum thickness (mm):',np.max(a[:,2]))
print('Maximum thinning (%):',a[iSB,4])
print('Location R0 (mm):',a[iSB,0])

print('====================================')
print('CSV and figures saved successfully')
print('====================================')
\"\"\")""")
#: ====================================
#: THICKNESS AND THINNING RESULTS
#: ====================================
#: Initial thickness (mm): 0.8200000156648457
#: Number of node pairs: 801
#: Unmatched nodes: 0
#: --- Deep Drawing ---
#: Minimum thickness (mm): 0.7080969399038118
#: Maximum thickness (mm): 0.924147871138622
#: Maximum thinning (%): 13.646716295523998
#: Location R0 (mm): 59.50000137090683
#: --- Springback ---
#: Minimum thickness (mm): 0.7084137124267118
#: Maximum thickness (mm): 0.9239772513693495
#: Maximum thinning (%): 13.60808550078638
#: Location R0 (mm): 59.50000137090683
#: ====================================
#: CSV and figures saved successfully
#: ====================================
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
mdb.save()
#: The model database has been saved to "C:\temp\Deep_Drawing\Deep_Drawing_CAX4R.cae".
