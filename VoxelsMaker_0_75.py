##--------------------------------------------------------------------------
## ScriptName : voxelsMaker
## Contents   : create voxel from shape
## Author     : Joe Wu
## URL        : http://im3djoe.com
## Since      : 2024/09
## Version    : 0.75  First version for public test
## Install    : copy and paste entire code to a pyhotn script editor run it.
##              drag entire code to shelf to make a button.
##              required Maya 2023 or above
##--------------------------------------------------------------------------

import maya.cmds as mc
import maya.cmds as cmds
import maya.OpenMaya as om
import maya.api.OpenMaya as oma
import random

    
def voxelsMaker():
    if mc.window("voxelsMakerUI", exists = True):
        mc.deleteUI("voxelsMakerUI")
    voxelsMakerUI = mc.window("voxelsMakerUI",title = "voxelsMaker 0.75", w=340)
    
    mc.frameLayout(labelVisible= False)
    mc.columnLayout(adj=1)
    mc.text(l ='')
    mc.text(l ='------------------------ Creation --------------------------')  
    mc.rowColumnLayout(nc=6 ,cw=[(1,15),(2,50),(4,15),(5,70)])
    mc.text(l ='')
    mc.text(l ='Method')
    mc.radioButtonGrp('voxelMode',nrb=2, sl=1, cw=((1,60)), la2=("Speed", "Accuarate"))
    mc.setParent( '..' )
    mc.rowColumnLayout(nc=9 ,cw=[(1,20),(2,70),(3,30),(4,40),(5,32),(6,50),(7,5),(8,30),(9,20)])
    mc.text(l ='')
    mc.text(l =' Layer 1')
    mc.text(l ='size')
    mc.intField('voxelBoxSizeA', v = 3 )
    mc.text(l ='')
    mc.text(l ='Cube Gap')
    mc.text(l ='')
    mc.intField('voxelGap', v = 5)
    mc.text(l =' %')
    mc.setParent( '..' )
    mc.rowColumnLayout(nc=8 ,cw=[(1,20),(2,70),(3,30),(4,40),(5,30),(6,52),(7,5),(8,50)])
    mc.text(l ='')
    mc.checkBox('voxelBoxB', l= "Layer 2", v=0, cc = 'activeLeveThree()')
    mc.text(l ='size')
    mc.intField('voxelBoxSizeB', v = 2 )
    mc.text(l ='')
    mc.text(l ='Max Cube')
    mc.text(l ='')
    mc.intField('voxelMaxLimit', v = 10000 )
    mc.setParent( '..' )

    mc.rowColumnLayout(nc=6 ,cw=[(1,20),(2,70),(3,30),(4,40),(5,30),(6,106)])
    mc.text(l ='')
    mc.checkBox('voxelBoxC', l= "Layer 3", v=0, ed = 0)
    mc.text(l ='size')
    mc.intField('voxelBoxSizeC', v = 1 )
    
    mc.setParent( '..' )
    mc.text(l ='')
    mc.rowColumnLayout(nc=10 ,cw=[(1,20),(2,60),(3,5),(4,60),(5,5),(6,50),(7,2),(8,20),(9,5),(10,60)])
    mc.text(l ='')
    mc.button( l= 'Standard', c= 'voxelsMakerCreate(0)' ,h =20)
    mc.text(l ='')
    mc.button( l= 'X-mirror', c= 'voxelsMakerCreate(1)' ,h =20,bgc = (0.2,0.5,0.4))
    mc.text(l ='')
    mc.button( l= 'Region', c= 'voxelsMakerCreate(2)' ,h =20 ,bgc = (0.2,0.4,0.5))
    mc.text(l ='')
    mc.button( l= '[]', c= 'vmRegionBoxCreate()' ,h =20,bgc = (0.2,0.4,0.5))
    mc.text(l ='')
    mc.button( l= 'Batch', c= 'voxelsMakerCreateBatch()' ,h =20,bgc = (0.4,0.2,0.3))
    mc.setParent( '..' )
    mc.columnLayout(adj=1)
    mc.text(l ='')
    mc.text(l ='--------------------- unCollisions -------------------------')  
    mc.text(l ='')
    mc.rowColumnLayout(nc=10 ,cw=[(1,5),(2,70),(3,30),(4,30),(5,30),(6,30),(7,40),(8,20),(9,50),(10,40)])
    mc.text(l ='')
    mc.text(l ='Push Axis')
    mc.checkBox('CRX', l= "X", v=1 )  
    mc.checkBox('CRY', l= "Y", v=1 )  
    mc.checkBox('CRZ', l= "Z", v=1 )    
    mc.intField('CRPushNumber', v = 2 )
    mc.text(l ='times')
    mc.intField('CRPushIntensity', v = 1 )
    mc.text(l ='Intensity')
    mc.text(l ='')  
    mc.setParent( '..' )      
    mc.rowColumnLayout(nc=4 ,cw=[(1,145),(2,40),(3,3),(4,106)])
    mc.text(l ='')
    mc.button('undoCollisionPos', l= 'unDo', c= 'voxelsMakerCollisionsUndo()' ,h =22,en=0)
    mc.text(l ='')
    mc.button( l= 'Collisions Resolve', c= 'voxelsMakerResolveCollisions()' ,h =22)
    mc.setParent( '..' )                                 
    mc.columnLayout(adj=1)
    mc.text(l ='')
    mc.text(l ='----------------------- Bevel & Colour ---------------------')  
    mc.text(l ='')  
    mc.rowColumnLayout(nc=10 ,cw=[(1,5),(2,50),(3,40),(4,10),(5,50),(6,20),(7,10),(8,50),(9,10),(10,50)])
    mc.text(l ='')  
    mc.text(l ='Width')
    mc.floatField('vmBevelWidth', v = 0.12,pre=3 )
    
    mc.text(l ='') 
    mc.text(l ='Segment')
    mc.intField('vmBevelSegment', v = 3 )
    mc.text(l ='')  
    mc.button( l= 'Bevel', c= 'bevelVoxel()' ,h =20)
    mc.text(l ='')  
    mc.button( l= 'Colour', c= 'colourVoxel()' ,h =20)
    mc.text(l ='')
    mc.showWindow(voxelsMakerUI)

def voxelsMakerCollisionsUndo():
    global rCCubePosition
    
    for r in rCCubePosition:
        obj = r[0]
        if mc.objExists(obj):
            mc.setAttr((obj+'.translate'), r[1][0][0],r[1][0][1],r[1][0][2])

def voxelsMakerResolveCollisions():
    topNode = ''
    getGrp = ''
    selList = mc.ls(sl=1,fl=1,l=1)
    parentNode = mc.listRelatives(selList, ap=True, fullPath=True)
    if parentNode:
        topNode = parentNode[0].split('|')[1]
    else:
        topNode = selList[0]
        
    if '_voxel' in topNode :
        getGrp = topNode
    
    intensityV = mc.intField('CRPushIntensity',q=1, v = 1 )
    if getGrp:
        if '_voxel' in getGrp:
            getSubGrp = mc.ls('|'+ getGrp+ '|' + '*_cubeGrp*')
            if len(getSubGrp) > 1:
                if len(getSubGrp)>1:
                    pushNumber = mc.intField('CRPushNumber',q=1, v = 1)
                    boxASize = mc.intField('voxelBoxSizeA',q=1, v=1 )
                    boxGap   = mc.intField('voxelGap', q=1,v=1)
                    gapSize = boxASize * boxGap / 100
                    transformNodesA = []
                    transformNodesB = []
                    transformNodesC = []
                    transformNodesA = mc.ls(getSubGrp[0], dag=True, type='transform',l=1)
                    transformNodesA.remove(transformNodesA[0])
                    transformNodesB = mc.ls(getSubGrp[1], dag=True, type='transform',l=1)
                    transformNodesB.remove(transformNodesB[0])
                    
                    if len(getSubGrp) > 2:
                        transformNodesC = mc.ls(getSubGrp[2], dag=True, type='transform',l=1)
                        transformNodesC.remove(transformNodesC[0])
                    
                    tCP = mc.xform(getSubGrp[0], query=True, worldSpace=True, piv=True)
                    lockCubes = []                
                    moveCubes = transformNodesA + transformNodesB + transformNodesC
                    if parentNode: 
                        for s in selList:
                            if getSubGrp[0] in s:
                                lockSelCube.append(s)
                        selMoveCubes = list(set(selList) -  set(lockSelCube))
                        lockCubes = list(set(moveCubes) -set(selMoveCubes))
                    else:                   
                        lockCubes = transformNodesA
                    
                    numberToMove = len(moveCubes) - len(lockCubes)
                    moveGo = 1
                    if numberToMove > 1000:
                        result = mc.confirmDialog(title="Warning",
                            message="More than " + str(len(totalNumber)) +" cubes needs to check,\nCan be very slow,\nDo you want to continue?",
                            button=["Continue", "Stop"],
                            defaultButton="Continue",
                            cancelButton="Stop",
                            dismissString="Stop",
                            icon="warning"
                            )
                        if result == "Stop":
                            print("stopped")
                            moveGo = 0
                        else:
                            moveGo = 1
                    else:
                        moveGo = 1
                    
                    if moveGo == 1: 
                        pushDist= intensityV * gapSize
                        resolveCubeCollisions(moveCubes, lockCubes ,pushNumber,pushDist,tCP)
                        mc.button('undoCollisionPos', e=1, en=1)
                        
                      
def checkMinNumber(getTargetMesh):
    boxASize = mc.intField('voxelBoxSizeA',q=1, v=1 )
    boxBSize = mc.intField('voxelBoxSizeB',q=1, v=1 )
    boxCSize = mc.intField('voxelBoxSizeC',q=1, v=1 )
    layerBAct= mc.checkBox('voxelBoxB',q=1 , v=1)
    layerCAct= mc.checkBox('voxelBoxC',q=1 , v=1)
    totalCubeSize = 0
    bbox = mc.exactWorldBoundingBox(getTargetMesh)
    min_x, min_y, min_z, max_x, max_y, max_z = bbox
    sphere_width = max_x - min_x
    sphere_height = max_y - min_y
    sphere_depth = max_z - min_z
        
    size_x = int(sphere_width / boxASize) + 1
    size_y = int(sphere_height / boxASize) + 1
    size_z = int(sphere_depth / boxASize) + 1
    totalCubeSize = totalCubeSize + size_x*size_y*size_z
    
    if layerBAct == 1:
        size_x = int(sphere_width / boxBSize) + 1
        size_y = int(sphere_height / boxBSize) + 1
        size_z = int(sphere_depth / boxBSize) + 1
        totalCubeSize = totalCubeSize + size_x*size_y*size_z
    if layerCAct == 1:
        size_x = int(sphere_width / boxCSize) + 1
        size_y = int(sphere_height / boxCSize) + 1
        size_z = int(sphere_depth / boxCSize) + 1
        totalCubeSize = totalCubeSize + size_x*size_y*size_z
    return totalCubeSize
 
 
def voxelsMakerCreateBatch():
    result = mc.confirmDialog(title="Warning",
        message="It CAN NOT be stopped during batch mode,\nDOUBLE CHECK your mesh selection and setting,\nDo you want to continue?",
        button=["Yes", "No"],
        defaultButton="Yes",
        cancelButton="No",
        dismissString="No",
        icon="warning"
        )
    if result == "No":
        print("stopped")
    else:
        meshList = mc.ls(sl=1,fl=1)
        for m in meshList:
            mc.select(m)
            voxelsMakerCreate(0)
                
def voxelsMakerCreate(mode):
    global rCCubePosition
    rCCubePosition = []
    getMax = mc.intField('voxelMaxLimit',q=1, v=1 )
    boxASize = mc.intField('voxelBoxSizeA',q=1, v=1 )
    boxBSize = mc.intField('voxelBoxSizeB',q=1, v=1 )
    boxCSize = mc.intField('voxelBoxSizeC',q=1, v=1 )
    layerBAct= mc.checkBox('voxelBoxB',q=1 , v=1)
    layerCAct= mc.checkBox('voxelBoxC',q=1 , v=1)
    boxGap   = mc.intField('voxelGap', q=1,v=1)
    gapSize = boxASize * boxGap / 100
    regionMode = 1
    collectGrp = []
    cageDataB = ''
    cageDataC = ''
    getTargetMesh = mc.ls(sl=1,fl=1)
    if len(getTargetMesh) == 1 and getTargetMesh[0] != "vmRegion" :
        getTargetMesh = getTargetMesh[0]
        info = checkMinNumber(getTargetMesh) 
        createGo = 1
        if info > getMax:
            result = mc.confirmDialog(title="Warning",
                message="Cube Size may be too small,\nNumber to check for this build is "  + str(info) + " ,\nLarger than Max Limit ,\nDo you want to continue?",
                button=["Continue", "Stop"],
                defaultButton="Continue",
                cancelButton="Stop",
                dismissString="Stop",
                icon="warning"
                )
            if result == "Stop":
                print("Creation stopped.")
                createGo = 0
            else:
                createGo = 1
        else:
            createGo = 1
        if createGo == 1:
            grpDataA = []
            grpDataB = []
            grpDataC = []
            #getTargetMesh = 'pSphere1'    
            #boxASize = 3
            #gapSize = 0.1
            #mode = 2        
            grpDataA= voxelsCubes(boxASize, gapSize , getTargetMesh, mode)
            if grpDataA:
                #grpCreated = createCubeFromData(getTargetMesh,grpDataA,boxASize,gapSize)
                cubeCreateList = removeFromCage(grpDataA, getTargetMesh)
                if cubeCreateList:
                    grpCreated = createCubeFromData(getTargetMesh,cubeCreateList,boxASize,gapSize)
                    collectGrp.append(grpCreated) 
                    if layerBAct:
                        transformNodes = mc.ls(collectGrp[-1], dag=True, type='transform',l=1)
                        transformNodes.remove(transformNodes[0])
                        if transformNodes:
                            cageDataB = makeMergeCage(collectGrp[-1],boxASize,gapSize)
                            if cageDataB:
                                #mc.select(cageDataB)
                                mc.Triangulate()
                                mc.setAttr(cageDataB+'.visibility',0)
                        grpDataB = voxelsCubes(boxBSize, gapSize, getTargetMesh, mode)
                        
                        if grpDataB:
                            cubeRemoveOut = removeFromCage(grpDataB, getTargetMesh)
                            cubeRemoveInner = removeInnerCage(cubeRemoveOut,cageDataB)
                            grpCreated = createCubeFromData(getTargetMesh,cubeRemoveInner,boxBSize,gapSize)
                            collectGrp.append(grpCreated)
                            if layerCAct:
                                transformNodes = mc.ls(collectGrp[-1], dag=True, type='transform',l=1)
                                transformNodes.remove(transformNodes[0])
                                if transformNodes:
                                    cageDataC = makeMergeCage(collectGrp[-1],boxBSize,gapSize)
                                    if cageDataC:
                                        #mc.select(cageDataC)
                                        mc.Triangulate()
                                        mc.setAttr(cageDataC+'.visibility',0)
                                grpDataC = voxelsCubes(boxCSize, gapSize, getTargetMesh,mode)
                                if grpDataC:
        
                                    cubeRemoveOut = removeFromCage(grpDataC, getTargetMesh)
                                    cubeRemoveInnerA = removeInnerCage(cubeRemoveOut,cageDataB)
                                    cubeRemoveInnerB = removeInnerCage(cubeRemoveInnerA,cageDataC)
                                    grpCreated = createCubeFromData(getTargetMesh,cubeRemoveInnerB,boxCSize,gapSize)
                                    collectGrp.append(grpCreated)
        
                    checkInnerCage = mc.listRelatives(getTargetMesh, c=True, fullPath=True, typ = 'transform')
                    if checkInnerCage:
                        getRemoveCube = removeProxyCage(collectGrp[0], checkInnerCage[0])
                        if getRemoveCube:
                            transformNodes = mc.ls(collectGrp[0], dag=True, type='transform',l=1)
                            transformNodes.remove(transformNodes[0])
                            toRemove = list(set(transformNodes) - set(getRemoveCube))
                            mc.delete(toRemove)
                            
                    mc.group(em=1, n=getTargetMesh+'_voxel01')
                    newGrp = mc.ls(sl=1)[0]
                    cp = mc.xform(getTargetMesh, query=True, worldSpace=True, piv=True)
                    mc.move( cp[0],cp[1],cp[2], newGrp)
                    mc.parent(collectGrp , newGrp)
                    
                    #mc.setAttr(getTargetMesh+'.visibility',0)
                    getSubGrp = mc.ls('|' + newGrp + '|*_cubeGrp*',l=1)
                    for x in getSubGrp:
                        posiCubes = mc.ls(x, dag=1, type='transform',l=1)
                        posiCubes.remove(posiCubes[0])
                        for p in posiCubes:
                            posi = mc.getAttr(p + '.translate')
                            dataSet = [p, (posi)]
                            rCCubePosition.append(dataSet)
                    if mc.objExists((getTargetMesh +'*_Cage')):
                        mc.delete((getTargetMesh +'*_Cage'))
                    if mode == 1:
                        bbox = mc.exactWorldBoundingBox(getTargetMesh)
                        if bbox[3] > 0: #if small than zero mean nothing to mirror 
                            cp = mc.xform(getTargetMesh, query=True, worldSpace=True, piv=True)
                            subGrp = mc.listRelatives(newGrp, c=True, fullPath=True, typ = 'transform')
                            for s in subGrp:
                                mc.move(cp[0],cp[1],cp[2],(s+'.scalePivot'), (s+'.rotatePivot'), worldSpace=1 )
                                dGrp = mc.duplicate(s,smartTransform=1,rr=1)
                                mc.setAttr((dGrp[0] + '.scaleX'),-1)
                                dCubes = mc.listRelatives(dGrp[0], c=True, fullPath=True, typ = 'transform')
                                for d in dCubes:
                                    mc.polyNormal(d, normalMode=0, userNormalMode=0, ch=0)
                                mc.parent(dCubes,s)
                                mc.makeIdentity(apply=True, scale=True )
                                mc.delete(dGrp[0])
                    mc.select(newGrp)    
                else:
                    print('Cube Size too large')

def makeMergeCage(grpName,cubeSize,cubeGap):
    transformNodes = mc.ls(grpName, dag=True, type='transform',l=1)
    transformNodes.remove(transformNodes[0])
    recordName = []
    if len(transformNodes) > 1:
        dGrp= mc.duplicate(grpName,rr=1)
        transformNodesAll = mc.ls(dGrp, dag=True, type='transform',l=1)
        transformNodesAll.remove(transformNodesAll[0])
        scale_factor = ((cubeSize + (cubeGap*3/2)) / cubeSize)
        for t in transformNodesAll:
            mc.setAttr((t+'.scale'),scale_factor,scale_factor,scale_factor)
        mc.select(dGrp)
        mc.PolygonBooleanUnion()
        mc.delete(all=1,e=1, ch=1)
        shortName = grpName.replace('|', '')
        mc.rename(shortName +'_Cage')
        recordName = mc.ls(sl=1,fl=1,l=1)[0]
        mc.polySoftEdge(ch=0, angle=0.3)
        mc.ConvertSelectionToEdges()
        mc.polySelectConstraint(type=32768, m=3, sm=2)
        mc.polyDelEdge(cv=1)
        mc.polySelectConstraint(dis=True)
        mc.select(recordName+'.vtx[*]')
        mc.delete()
        mc.transferAttributes(transformNodes,(shortName +'_Cage'),transferPositions=1, transferNormals=0, transferUVs=2, transferColors=2,sampleSpace=0, sourceUvSpace='map1', searchMethod=0, flipUVs=0, colorBorders=1)
        mc.delete((shortName +'_Cage'),constructionHistory=True)
        mc.select(shortName +'_Cage')
        mc.CenterPivot()
        return recordName

def activeLeveThree():
    checkState = mc.checkBox('voxelBoxB', q=1 ,v=1)
    if checkState == 0:
        mc.checkBox('voxelBoxC', e=1, v=0, ed = 0)
    else:
        mc.checkBox('voxelBoxC', e=1, v=0, ed = 1)
        
##########################################################

def removeProxyCage(cubeGrp, cageName):
    transform_nodes = mc.ls(cubeGrp, dag=True, type='transform',l=1)
    transform_nodes.remove(cubeGrp)
    toDeleteGrp = []
    dag_path = om.MDagPath()
    sel = om.MSelectionList()
    sel.add(cageName)
    sel.getDagPath(0, dag_path)
    mfn_mesh = om.MFnMesh(dag_path)
        
    toDelectGrp = []
    mode = mc.radioButtonGrp('voxelMode',q=1 , sl=1)
    for cuebX in transform_nodes:
        point = mc.xform(cuebX, query=True, worldSpace=True, piv=True)
        raySource = om.MFloatPoint(point[0], point[1], point[2], 1.0)
        if mode == 1:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(0.0 , 1.0 , 0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.0001
                )
            if len(hit_faces) == 0:
                toDelectGrp.append(cuebX)
            elif len(hit_faces) > 1:
                toDelectGrp.append(cuebX)
        else:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(1 , 0 , 0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.0001
                )
            if len(hit_faces) == 0:
                toDelectGrp.append(cuebX)
            elif len(hit_faces) > 1:
                hit_faces = om.MIntArray()
                hit_points = om.MFloatPointArray()
                hit_ray_params = om.MFloatArray()
                has_int = mfn_mesh.allIntersections(
                    raySource,
                    om.MFloatVector(0 , 1 , 0),
                    None,
                    None,
                    False,
                    om.MSpace.kWorld,
                    999999,
                    False,
                    mfn_mesh.autoUniformGridParams(),
                    False,
                    hit_points,
                    hit_ray_params,
                    hit_faces,
                    None,
                    None,
                    None,
                    0.0001
                    )
                if len(hit_faces) == 0:
                    toDelectGrp.append(cuebX)
                elif len(hit_faces) > 1:
                    hit_faces = om.MIntArray()
                    hit_points = om.MFloatPointArray()
                    hit_ray_params = om.MFloatArray()
                    has_int = mfn_mesh.allIntersections(
                        raySource,
                        om.MFloatVector(0 , 0 , 1),
                        None,
                        None,
                        False,
                        om.MSpace.kWorld,
                        999999,
                        False,
                        mfn_mesh.autoUniformGridParams(),
                        False,
                        hit_points,
                        hit_ray_params,
                        hit_faces,
                        None,
                        None,
                        None,
                        0.0001
                        )
                    if len(hit_faces) == 0:
                        toDelectGrp.append(cuebX)
                    elif len(hit_faces) > 1:
                        hit_faces = om.MIntArray()
                        hit_points = om.MFloatPointArray()
                        hit_ray_params = om.MFloatArray()
                        has_int = mfn_mesh.allIntersections(
                            raySource,
                            om.MFloatVector(-1 , 0 , 0),
                            None,
                            None,
                            False,
                            om.MSpace.kWorld,
                            999999,
                            False,
                            mfn_mesh.autoUniformGridParams(),
                            False,
                            hit_points,
                            hit_ray_params,
                            hit_faces,
                            None,
                            None,
                            None,
                            0.0001
                            )
                        if len(hit_faces) == 0:
                            toDelectGrp.append(cuebX)
                        elif len(hit_faces) > 1:
                            hit_faces = om.MIntArray()
                            hit_points = om.MFloatPointArray()
                            hit_ray_params = om.MFloatArray()
                            has_int = mfn_mesh.allIntersections(
                                raySource,
                                om.MFloatVector(0 , -1 , 0),
                                None,
                                None,
                                False,
                                om.MSpace.kWorld,
                                999999,
                                False,
                                mfn_mesh.autoUniformGridParams(),
                                False,
                                hit_points,
                                hit_ray_params,
                                hit_faces,
                                None,
                                None,
                                None,
                                0.0001
                                )
                            if len(hit_faces) == 0:
                                toDelectGrp.append(cuebX)
                            elif len(hit_faces) > 1:
                                hit_faces = om.MIntArray()
                                hit_points = om.MFloatPointArray()
                                hit_ray_params = om.MFloatArray()
                                has_int = mfn_mesh.allIntersections(
                                    raySource,
                                    om.MFloatVector(0 ,0 ,-1),
                                    None,
                                    None,
                                    False,
                                    om.MSpace.kWorld,
                                    999999,
                                    False,
                                    mfn_mesh.autoUniformGridParams(),
                                    False,
                                    hit_points,
                                    hit_ray_params,
                                    hit_faces,
                                    None,
                                    None,
                                    None,
                                    0.0001
                                    )
                                if len(hit_faces) == 0:
                                    toDelectGrp.append(cuebX)
                                elif len(hit_faces) > 1:
                                    toDelectGrp.append(cuebX)
    return toDelectGrp


def vmRegionBoxCreate():
    if not mc.objExists('vmRegion'):
        getTargetMesh = mc.ls(sl=1,fl=1)
        if getTargetMesh:
            # Create lattice
            ea = mc.lattice(divisions=(2, 2, 2), objectCentered=True, ldv=(2, 2, 2))
            BBcenter = mc.xform(ea[1], query=True, translation=True)
            BBrotate = mc.xform(ea[1], query=True, rotation=True)
            BBscale = mc.xform(ea[1], query=True, scale=True)
            
            # Create BBcube
            BBcube = mc.polyCube(width=1, height=1, depth=1, subdivisionsX=1, subdivisionsY=1, subdivisionsZ=1, axis=(0, 1, 0), constructionHistory=False, name="BBcube")
            
            # Set BBcube transformations
            mc.xform(BBcube[0], translation=(BBcenter[0], BBcenter[1], BBcenter[2]))
            mc.xform(BBcube[0], rotation=(BBrotate[0], BBrotate[1], BBrotate[2]))
            mc.xform(BBcube[0], scale=(BBscale[0], BBscale[1], BBscale[2]))
            mc.delete(ea)
            mc.rename('vmRegion')
            mc.setAttr("vmRegion.overrideEnabled", 1)
            mc.setAttr("vmRegion.overrideLevelOfDetail", 1)
            mc.setAttr("vmRegion.overrideEnabled", 1)
            mc.setAttr("vmRegion.overrideRGBColors", 1)
            mc.setAttr("vmRegion.overrideColorRGB", 1, 0, 0)
        else:
            print("Please select ONE target mesh~")


#targetMesh = 'pSphere1'    
#cubeSize = 3
#spacing = 0.1
def voxelsCubes(cubeSize,spacing,targetMesh,rederMode):
    createGo = 1
    if rederMode == 2 :
        if mc.objExists('vmRegion'):
            targetMesh = 'vmRegion'
        else:
            createGo = 0
            result = mc.confirmDialog(title="Warning",
                message="no region box found ,\nDo you want to create one?",
                button=["Yes", "No"],
                defaultButton="Yes",
                cancelButton="No",
                dismissString="No",
                icon="warning"
                )
            if result == "No":
                print("Creation stopped.")
            else:
                vmRegionBoxCreate()
                
    else: 
        mc.select(targetMesh)
        mc.FreezeTransformations()
        mc.CenterPivot()
        if rederMode == 1 :
            tCP = mc.xform(targetMesh, query=True, worldSpace=True, piv=True)
            mc.xform(ws=1, piv=(0,tCP[1],tCP[2]))
    if createGo == 1:
        bbox = mc.exactWorldBoundingBox(targetMesh)
        tCP = mc.xform(targetMesh, query=True, worldSpace=True, piv=True)
        # Calculate the grid dimensions based on the sphere's size and gap
        min_x, min_y, min_z, max_x, max_y, max_z = bbox
        sphere_width = max_x - min_x
        sphere_height = max_y - min_y
        sphere_depth = max_z - min_z
        size_x = int(sphere_width / cubeSize) + 1
        size_y = int(sphere_height / cubeSize) + 1
        size_z = int(sphere_depth / cubeSize) + 1
        if size_x % 2 == 1:
            size_x = size_x + 1
        if size_y % 2 == 1:
            size_y = size_y + 1
        if size_z % 2 == 1:
            size_z = size_z + 1
        if rederMode == 2:
            size_x = size_x - 2
            size_y = size_y - 2
            size_z = size_z - 2

        centreX = ((size_x * cubeSize) + ((size_x-1)*spacing))/2-(cubeSize/2)
        centreY = ((size_y * cubeSize) + ((size_y-1)*spacing))/2-(cubeSize/2)
        centreZ = ((size_z * cubeSize) + ((size_z-1)*spacing))/2-(cubeSize/2)
        #totalCubeSize = size_x*size_y*size_z
        #print(totalCubeSize)
        cubeData =  []
        if rederMode == 1 :
            sphere_width = min_x * -1
            size_x = int(sphere_width / cubeSize) + 1
            if size_x % 2 == 1:
                size_x = size_x + 1
            newXStart = size_x * cubeSize
            
            for x in range(int(size_x)):
                for y in range(size_y):
                    for z in range(size_z):
                        cubePosition = ( (((x * (cubeSize + spacing)) *-1) - (spacing/2)- (cubeSize/2)) , ((y * (cubeSize + spacing)) + tCP[1] - centreY), ( (z * (cubeSize + spacing)) +  tCP[2] - centreZ)  )           
                        cubeData.append(cubePosition)
                
        else:
            for x in range(int(size_x)):
                for y in range(size_y):
                    for z in range(size_z):
                        cubePosition = ( ((x * (cubeSize + spacing)) + tCP[0] - centreX ) , ((y * (cubeSize + spacing)) + tCP[1] - centreY), ( (z * (cubeSize + spacing)) +  tCP[2] - centreZ) )           
                        cubeData.append(cubePosition)
        return cubeData


def createCubeFromData(targetMesh, cubeData,cubeSize,spacing):
    cubeGrp = []
    for d in cubeData:
        cube = mc.polyCube(width = cubeSize, height = cubeSize, depth = cubeSize)[0]
        mc.move(d[0],d[1],d[2],cube)
        cubeGrp.append(cube)
        
    mc.select(cubeGrp)
    mc.group(n=(targetMesh + '_cubeGrp01'))
    currentGrp = mc.ls(sl=1,fl=1,l=1)
    return currentGrp[0]
    

def removeFromCage(cubeGrp, cageName):
    dag_path = om.MDagPath()
    sel = om.MSelectionList()
    sel.add(cageName)
    sel.getDagPath(0, dag_path)
    mfn_mesh = om.MFnMesh(dag_path)
    toCreateGrp = []
    mode = mc.radioButtonGrp('voxelMode',q=1 , sl=1)
    for cuebX in cubeGrp:
        point = cuebX
        raySource = om.MFloatPoint(point[0], point[1], point[2], 1.0)
        if mode == 1:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(0.0 ,1.0 ,0.0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.01
                )
            if len(hit_faces) == 1:
                toCreateGrp.append(cuebX)
        else:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(1.0 , 0.0 , 0.0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.01
                )
            if len(hit_faces) == 1:
                toCreateGrp.append(cuebX)
            elif len(hit_faces) > 1:
                hit_faces = om.MIntArray()
                hit_points = om.MFloatPointArray()
                hit_ray_params = om.MFloatArray()
                has_int = mfn_mesh.allIntersections(
                    raySource,
                    om.MFloatVector(0.0 , 1.0 , 0.0),
                    None,
                    None,
                    False,
                    om.MSpace.kWorld,
                    999999,
                    False,
                    mfn_mesh.autoUniformGridParams(),
                    False,
                    hit_points,
                    hit_ray_params,
                    hit_faces,
                    None,
                    None,
                    None,
                    0.01
                    )
                if len(hit_faces) == 1:
                    toCreateGrp.append(cuebX)
                elif len(hit_faces) > 1:
                    hit_faces = om.MIntArray()
                    hit_points = om.MFloatPointArray()
                    hit_ray_params = om.MFloatArray()
                    has_int = mfn_mesh.allIntersections(
                        raySource,
                        om.MFloatVector(0.0 , 0.0 , 1.0),
                        None,
                        None,
                        False,
                        om.MSpace.kWorld,
                        999999,
                        False,
                        mfn_mesh.autoUniformGridParams(),
                        False,
                        hit_points,
                        hit_ray_params,
                        hit_faces,
                        None,
                        None,
                        None,
                        0.01
                        )
                    if len(hit_faces) == 1:
                        toCreateGrp.append(cuebX)
                    elif len(hit_faces) > 1:
                        hit_faces = om.MIntArray()
                        hit_points = om.MFloatPointArray()
                        hit_ray_params = om.MFloatArray()
                        has_int = mfn_mesh.allIntersections(
                            raySource,
                            om.MFloatVector(-1.0 , 0.0 , 0.0),
                            None,
                            None,
                            False,
                            om.MSpace.kWorld,
                            999999,
                            False,
                            mfn_mesh.autoUniformGridParams(),
                            False,
                            hit_points,
                            hit_ray_params,
                            hit_faces,
                            None,
                            None,
                            None,
                            0.01
                            )
                        if len(hit_faces) == 1:
                            toCreateGrp.append(cuebX)
                        elif len(hit_faces) > 1:
                            hit_faces = om.MIntArray()
                            hit_points = om.MFloatPointArray()
                            hit_ray_params = om.MFloatArray()
                            has_int = mfn_mesh.allIntersections(
                                raySource,
                                om.MFloatVector(0.0,-1.0 ,0.0),
                                None,
                                None,
                                False,
                                om.MSpace.kWorld,
                                999999,
                                False,
                                mfn_mesh.autoUniformGridParams(),
                                False,
                                hit_points,
                                hit_ray_params,
                                hit_faces,
                                None,
                                None,
                                None,
                                0.01
                                )
                            if len(hit_faces) == 1:
                                toCreateGrp.append(cuebX)
                            elif len(hit_faces) > 1:
                                hit_faces = om.MIntArray()
                                hit_points = om.MFloatPointArray()
                                hit_ray_params = om.MFloatArray()
                                has_int = mfn_mesh.allIntersections(
                                    raySource,
                                    om.MFloatVector(0.0 ,0.0 ,-1.0),
                                    None,
                                    None,
                                    False,
                                    om.MSpace.kWorld,
                                    999999,
                                    False,
                                    mfn_mesh.autoUniformGridParams(),
                                    False,
                                    hit_points,
                                    hit_ray_params,
                                    hit_faces,
                                    None,
                                    None,
                                    None,
                                    0.01
                                    )
                                if len(hit_faces) == 1:
                                    toCreateGrp.append(cuebX)
    return toCreateGrp


def removeInnerCage(cubeGrp, cageName):
    dag_path = om.MDagPath()
    sel = om.MSelectionList()
    sel.add(cageName)
    sel.getDagPath(0, dag_path)
    mfn_mesh = om.MFnMesh(dag_path)
    toCreateGrpB = []
    mode = mc.radioButtonGrp('voxelMode',q=1 , sl=1)
    for cuebX in cubeGrp:
        point = cuebX
        raySource = om.MFloatPoint(point[0], point[1], point[2], 1.0)
        if mode == 1:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(0.0 , 1.0 , 0.0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.01
                )
            if len(hit_faces) == 0:
                toCreateGrpB.append(cuebX)
        else:
            hit_faces = om.MIntArray()
            hit_points = om.MFloatPointArray()
            hit_ray_params = om.MFloatArray()
            has_int = mfn_mesh.allIntersections(
                raySource,
                om.MFloatVector(1.0 , 0.0 , 0.0),
                None,
                None,
                False,
                om.MSpace.kWorld,
                999999,
                False,
                mfn_mesh.autoUniformGridParams(),
                False,
                hit_points,
                hit_ray_params,
                hit_faces,
                None,
                None,
                None,
                0.01
                )
            if len(hit_faces) == 0:
                toCreateGrpB.append(cuebX)
            else:
                hit_faces = om.MIntArray()
                hit_points = om.MFloatPointArray()
                hit_ray_params = om.MFloatArray()
                has_int = mfn_mesh.allIntersections(
                    raySource,
                    om.MFloatVector(0.0 , 1.0 , 0.0),
                    None,
                    None,
                    False,
                    om.MSpace.kWorld,
                    999999,
                    False,
                    mfn_mesh.autoUniformGridParams(),
                    False,
                    hit_points,
                    hit_ray_params,
                    hit_faces,
                    None,
                    None,
                    None,
                    0.01
                    )
                if len(hit_faces) == 0:
                    toCreateGrpB.append(cuebX)
                else:
                    hit_faces = om.MIntArray()
                    hit_points = om.MFloatPointArray()
                    hit_ray_params = om.MFloatArray()
                    has_int = mfn_mesh.allIntersections(
                        raySource,
                        om.MFloatVector(0.0 , 0.0 , 1.0),
                        None,
                        None,
                        False,
                        om.MSpace.kWorld,
                        999999,
                        False,
                        mfn_mesh.autoUniformGridParams(),
                        False,
                        hit_points,
                        hit_ray_params,
                        hit_faces,
                        None,
                        None,
                        None,
                        0.01
                        )
                    if len(hit_faces) == 0:
                        toCreateGrpB.append(cuebX)
                    else:
                        hit_faces = om.MIntArray()
                        hit_points = om.MFloatPointArray()
                        hit_ray_params = om.MFloatArray()
                        has_int = mfn_mesh.allIntersections(
                            raySource,
                            om.MFloatVector(-1.0 , 0.0 , 0.0),
                            None,
                            None,
                            False,
                            om.MSpace.kWorld,
                            999999,
                            False,
                            mfn_mesh.autoUniformGridParams(),
                            False,
                            hit_points,
                            hit_ray_params,
                            hit_faces,
                            None,
                            None,
                            None,
                            0.01
                            )
                        if len(hit_faces) == 0:
                            toCreateGrpB.append(cuebX)
                        else:
                            hit_faces = om.MIntArray()
                            hit_points = om.MFloatPointArray()
                            hit_ray_params = om.MFloatArray()
                            has_int = mfn_mesh.allIntersections(
                                raySource,
                                om.MFloatVector(0.0 , -1.0 , 0.0),
                                None,
                                None,
                                False,
                                om.MSpace.kWorld,
                                999999,
                                False,
                                mfn_mesh.autoUniformGridParams(),
                                False,
                                hit_points,
                                hit_ray_params,
                                hit_faces,
                                None,
                                None,
                                None,
                                0.01
                                )
                            if len(hit_faces) == 0:
                                toCreateGrpB.append(cuebX)
                            else:
                                hit_faces = om.MIntArray()
                                hit_points = om.MFloatPointArray()
                                hit_ray_params = om.MFloatArray()
                                has_int = mfn_mesh.allIntersections(
                                    raySource,
                                    om.MFloatVector(0.0 ,0.0 ,-1.0),
                                    None,
                                    None,
                                    False,
                                    om.MSpace.kWorld,
                                    999999,
                                    False,
                                    mfn_mesh.autoUniformGridParams(),
                                    False,
                                    hit_points,
                                    hit_ray_params,
                                    hit_faces,
                                    None,
                                    None,
                                    None,
                                    0.01
                                    )
                                if len(hit_faces) == 0:
                                    toCreateGrpB.append(cuebX)
    return toCreateGrpB

########################################################################

def bbIntersect(meshA, meshB):
    intersects = False

    dagPathA = om.MDagPath()
    dagPathB = om.MDagPath()

    selectionA = om.MSelectionList()
    selectionA.add(meshA)
    selectionA.getDagPath(0, dagPathA)

    selectionB = om.MSelectionList()
    selectionB.add(meshB)
    selectionB.getDagPath(0, dagPathB)

    iterA = om.MItMeshVertex(dagPathA)
    iterB = om.MItMeshVertex(dagPathB)

    lixA = []
    liyA = []
    lizA = []
    while not iterA.isDone():
        pt = iterA.position(om.MSpace.kWorld)
        lixA.append(pt.x)
        liyA.append(pt.y)
        lizA.append(pt.z)
        iterA.next()

    maxptA = om.MPoint(max(lixA), max(liyA), max(lizA))
    minptA = om.MPoint(min(lixA), min(liyA), min(lizA))
    bboxA = om.MBoundingBox(maxptA, minptA)

    lixB = []
    liyB = []
    lizB = []
    while not iterB.isDone():
        pt = iterB.position(om.MSpace.kWorld)
        lixB.append(pt.x)
        liyB.append(pt.y)
        lizB.append(pt.z)
        iterB.next()

    maxptB = om.MPoint(max(lixB), max(liyB), max(lizB))
    minptB = om.MPoint(min(lixB), min(liyB), min(lizB))
    bboxB = om.MBoundingBox(maxptB, minptB)

    intersects = bboxA.intersects(bboxB)
    return intersects

    
    
def resolveCubeCollisions(cube_names, lock_cubes=None, countMax=100, pushDistance=0.1, pushCenter=(0,0,0)):
    # Get the MFnTransform objects for the cubes
    pushDirX  = mc.checkBox('CRX', q=1, v=1 )  
    pushDirY  = mc.checkBox('CRY', q=1, v=1 )  
    pushDirZ  = mc.checkBox('CRZ', q=1, v=1 )  
    
    transform_objects = []
    for cube_name in cube_names:
        sel_list = oma.MSelectionList()
        sel_list.add(cube_name)
        dag_path = sel_list.getDagPath(0)
        fn_transform = oma.MFnTransform(dag_path)
        transform_objects.append(fn_transform)
        # Create a set of locked cube names for faster lookup
        locked_cubes_set = set(lock_cubes) if lock_cubes else set()
        # Loop until there are no more collisions
    num_collisions = 1
    count = 0
    while num_collisions > 0 and count < countMax:
        count +=  1
        print(count)
        num_collisions = 0
        # Check for collisions between each pair of cubes
        for i in range(len(transform_objects)):
            for j in range(i + 1, len(transform_objects)):
                meshA = transform_objects[i].fullPathName()
                meshB = transform_objects[j].fullPathName()
                # Skip collision resolution if any of the cubes is locked
                if (meshA in locked_cubes_set and
                        meshB in locked_cubes_set):
                    pass
                else:
                    # Get the bounding boxes of the cubes
                    result = bbIntersect(meshA, meshB)      
                    # Perform bounding box intersection test
                    if result == True:
                        weightA = 1
                        weightB = 1
                        # depends on the volumn, smaller get push harder
                        if (meshA not in locked_cubes_set and
                            meshB not in locked_cubes_set): 
                            vA = get_mesh_bounding_box_volume(meshA)
                            vB = get_mesh_bounding_box_volume(meshB)
                            weightA = vA/(vA+vB)
                            weightB = vB/(vA+vB)
                            if weightA > weightB:
                                weightA = weightA / 0.5
                                weightB = weightB * 2
                            elif weightB > weightA:
                                weightA = weightA * 2
                                weightB = weightB / 0.5                                

                        num_collisions += 1
                        
                        ##### push away from center
                        pivotA = mc.xform(meshA, query=True, translation=True, worldSpace=True)
                        pivotB = mc.xform(meshB, query=True, translation=True, worldSpace=True)
                        pivotC = pushCenter
                        pivotVecA = om.MVector(pivotA[0], pivotA[1], pivotA[2])
                        pivotVecB = om.MVector(pivotB[0], pivotB[1], pivotB[2])
                        pivotVecC = om.MVector(pivotC[0], pivotC[1], pivotC[2])
                        pivotVectorA = pivotVecC - pivotVecA
                        pivotVectorB = pivotVecC - pivotVecB
                        if(meshA not in locked_cubes_set):
                            directionAway = oma.MVector(pivotVectorA[0]*pushDirX ,pivotVectorA[1]*pushDirY , pivotVectorA[2]*pushDirZ ).normal()
                            translation_a = -directionAway * pushDistance
                            transform_objects[i].translateBy(translation_a, oma.MSpace.kWorld)
                        
                        if(meshB not in locked_cubes_set):
                            directionAway = oma.MVector(pivotVectorB[0]*pushDirX ,pivotVectorB[1]*pushDirY , pivotVectorB[2]*pushDirZ ).normal()
                            translation_b = -directionAway * pushDistance
                            transform_objects[j].translateBy(translation_b, oma.MSpace.kWorld)
                        #### push each other away
                        pivotVectorBoth = pivotVecB - pivotVecA
                        getRandomA = random_number_with_negative_chance()  
                        getRandomB = random_number_with_negative_chance() 
                        getRandomC = random_number_with_negative_chance() 
                        direction =[]
                        
                        if (pivotVectorBoth[0]*getRandomA*weightA  > pivotVectorBoth[1]*getRandomB*weightA and pivotVectorBoth[0]*getRandomA*weightA  > pivotVectorBoth[2]*getRandomC*weightA):
                            direction = oma.MVector(pivotVectorBoth[0]*getRandomA*weightA*pushDirX ,0 , 0 ).normal()
                        elif (pivotVectorBoth[1]*getRandomB*weightA  > pivotVectorBoth[0]*getRandomA*weightA  and pivotVectorBoth[1]*getRandomB*weightA  > pivotVectorBoth[2]*getRandomC*weightA):
                            direction = oma.MVector(0, pivotVectorBoth[1]*getRandomB*weightA*pushDirY, 0 ).normal()
                        else:
                            direction = oma.MVector(0, 0, pivotVectorBoth[2]*getRandomC*weightA*pushDirZ ).normal()
                        
                        if(meshA not in locked_cubes_set):
                            translation_a = -direction * pushDistance
                            transform_objects[i].translateBy(translation_a, oma.MSpace.kWorld)

                        if(meshB not in locked_cubes_set):
                            translation_b = direction * pushDistance
                            transform_objects[j].translateBy(translation_b, oma.MSpace.kWorld)

                        mc.refresh(f=True)


def random_number_with_negative_chance():
    if random.random() < 0.15:
        return random.uniform(-1, 0)  # Negative number
    else:
        return random.uniform(0, 1)  # Positive number


def get_mesh_bounding_box_volume(mesh_name):
    bbox_min = mc.getAttr(mesh_name + '.boundingBoxMin')[0]
    bbox_max = mc.getAttr(mesh_name + '.boundingBoxMax')[0]
    width = bbox_max[0] - bbox_min[0]
    height = bbox_max[1] - bbox_min[1]
    depth = bbox_max[2] - bbox_min[2]
    volume = width * height * depth
    return volume

def getClosestVertex(mayaMesh,pos=(0,0,0)):
    mVector = oma.MVector(pos)#using MVector type to represent position
    selectionList = oma.MSelectionList()
    selectionList.add(mayaMesh)
    dPath= selectionList.getDagPath(0)
    mMesh=oma.MFnMesh(dPath)
    ID = mMesh.getClosestPoint(oma.MPoint(mVector),space=oma.MSpace.kWorld)[1] #getting closest face ID
    list=mc.ls( mc.polyListComponentConversion (mayaMesh+'.f['+str(ID)+']',ff=True,tv=True),flatten=True)#face's vertices list
    #setting vertex [0] as the closest one
    d=mVector-oma.MVector(mc.xform(list[0],t=True,ws=True,q=True))
    smallestDist2=d.x*d.x+d.y*d.y+d.z*d.z #using distance squared to compare distance
    closest=list[0]
    #iterating from vertex [1]
    for i in range(1,len(list)) :
        d=mVector-oma.MVector(mc.xform(list[i],t=True,ws=True,q=True))
        d2=d.x*d.x+d.y*d.y+d.z*d.z
        if d2<smallestDist2:
            smallestDist2=d2
            closest=list[i]      
    return closest

def bevelVoxel():
    segmentsV =  mc.intField('vmBevelSegment',q=1, v = 1)
    fractionV =  mc.floatField('vmBevelWidth', q=1 , v = 1)
    voxelGrp = mc.ls(sl=1,fl=1)
    if len(voxelGrp) == 1:
        modelName = voxelGrp[0].split('_')[0]
        getSubGrp = mc.ls('|'+ voxelGrp[0] + '|' + '*_cubeGrp*')
        if getSubGrp:
            for g in getSubGrp:
                cubeList = mc.ls(g, dag=True, type='transform',l=1)
                mc.select(cubeList[0])
                cubeList.remove(cubeList[0])
                faceCount = mc.ls(cubeList[0] + ".f[*]",fl=1)
                if len(faceCount) == 6:
                    mc.polyBevel3(cubeList[0], segments=segmentsV, fraction=fractionV, offsetAsFraction=True, autoFit=True, depth=1, mitering=0, miterAlong=0,chamfer=True,  worldSpace=True, smoothingAngle=30, subdivideNgons=True, mergeVertices=True, mergeVertexTolerance=0.0001, miteringAngle=180, angleTolerance=180, ch=True)
                mc.select(cubeList[1:])
                mc.select(cubeList[0],add=1)
                mc.ReplaceObjects(0, 0, 1, 0)
                mc.select(voxelGrp)
            
def colourVoxel():
    voxelGrp = mc.ls(sl=1,fl=1)
    if len(voxelGrp) == 1:
        modelName = voxelGrp[0].split('_')[0]
        shape_nodes = mc.listRelatives(modelName, shapes=True)
        shadeEng = mc.listConnections(shape_nodes , type = 'shadingEngine')
        getSubGrp = mc.ls('|'+ voxelGrp[0] + '|' + '*_cubeGrp*')
        if getSubGrp:
            for g in getSubGrp:
                cubeList = mc.ls(g, dag=True, type='transform',l=1)
                cubeList.remove(cubeList[0])
                uvCheck = mc.polyListComponentConversion(cubeList[0],fv=1, tuv=1)
                uv_bbox = mc.polyEvaluate(uvCheck,boundingBoxComponent2d=True)
                move_u = -uv_bbox[0][0]
                move_v = -uv_bbox[1][0]
                mc.polyEditUV(uvCheck,u=move_u, v=move_v)
                mc.polyEditUV(uvCheck,pu=0, pv=0, su=0.0001, sv=0.0001)

                mc.sets(cubeList[0], e=True, forceElement= shadeEng[0])
                mc.select(cubeList[1:])
                mc.select(cubeList[0],add=1)
                mc.ReplaceObjects(0, 0, 1, 0)
                cubeList = mc.ls(g, dag=True, type='transform',l=1)
                cubeList.remove(cubeList[0])
                for c in cubeList:
                    wp = mc.xform(c, query=True, worldSpace=True, piv=True)[0:3]
                    test = getClosestVertex(modelName,wp)
                    uvCheck = mc.polyListComponentConversion(test,fv=1, tuv=1)
                    uv_position = mc.polyEditUV(uvCheck, query=True)
                    mc.polyEditUV((c+'.map[*]'),u=uv_position[0],v=uv_position[1])

voxelsMaker()
