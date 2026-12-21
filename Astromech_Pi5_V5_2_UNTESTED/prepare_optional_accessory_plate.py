"""Create an accessory-only project using the existing H2C preset/color template."""
import zipfile,re,struct,xml.etree.ElementTree as E
from pathlib import Path
root=Path(__file__).resolve().parent
src=root/'Astromech_Pi5_V5_2_H2C_PREP_UNTESTED.3mf'
dst=root/'Optional_Explorer_H2C_PREP_UNTESTED.3mf'
spec={
 '10':('Antenna_Long.stl',2,90,110),
 '12':('Antenna_Short.stl',2,125,110),
 '8':('Upper_Face_Accent.stl',2,165,110),
 '14':('Utility_Panel_print_twice.stl',5,205,110),
 '16':('Utility_Panel_print_twice.stl',5,245,110),
 '2':('Leg_Actuator_Fascia_print_twice.stl',5,105,185),
 '4':('Leg_Actuator_Fascia_print_twice.stl',5,145,185),
 '6':('Dock_Toe_Tread_print_twice.stl',5,185,185),
 '18':('Dock_Toe_Tread_print_twice.stl',5,225,185),
}
def meta(o):return {m.get('key'):m for m in o.findall('metadata') if m.get('key')}
def fmt(v):return format(v,'.9g')
def mesh(path):
    data=path.read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
    verts=[];indices={};triangles=[]
    for i in range(n):
        vals=struct.unpack_from('<12f',data,84+50*i);tri=[]
        for j in range(3):
            p=tuple(vals[3+j*3:6+j*3])
            if p not in indices:indices[p]=len(verts);verts.append(p)
            tri.append(indices[p])
        triangles.append(tri)
    mins=[min(v[a] for v in verts) for a in range(3)];maxs=[max(v[a] for v in verts) for a in range(3)];center=[(a+b)/2 for a,b in zip(mins,maxs)]
    vs='<vertices>\n'+''.join(' <vertex x="%s" y="%s" z="%s"/>\n'%tuple(fmt(v[i]-center[i]) for i in range(3)) for v in verts)+'</vertices>'
    ts='<triangles>\n'+''.join(' <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(t) for t in triangles)+'</triangles>'
    return vs,ts,n,center,(maxs[2]-mins[2])/2
with zipfile.ZipFile(src) as z:
    cfg=E.fromstring(z.read('Metadata/model_settings.config'))
    main=z.read('3D/3dmodel.model').decode()
    model=E.fromstring(main);ns={'m':model.tag.split('}')[0][1:]};pns='http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
    resources={x.get('id'):x for x in model.findall('m:resources/m:object',ns)}
    updates={};zhalf={}
    for o in cfg.findall('object'):
        oid=o.get('id')
        if oid not in spec:cfg.remove(o);continue
        f,color,x,y=spec[oid];path=root/'optional_accessory_STLs'/f
        vs,ts,n,center,height=mesh(path);zhalf[oid]=height
        props=meta(o);props['name'].set('value',f);props['extruder'].set('value',str(color))
        if 'enable_support' in props:props['enable_support'].set('value','0')
        part=o.find('part');pm=meta(part)
        for key in ('name','source_file'):
            if key in pm:pm[key].set('value',f)
        for i,axis in enumerate('xyz'):pm['source_offset_'+axis].set('value',fmt(center[i]))
        part.find('mesh_stat').set('face_count',str(n))
        for m in o.findall('metadata'):
            if 'face_count' in m.attrib:m.set('face_count',str(n))
        comp=resources[oid].find('m:components/m:component',ns);meshname=comp.get('{'+pns+'}path').lstrip('/')
        xml=z.read(meshname).decode();xml=re.sub(r'<vertices>.*?</vertices>',lambda _:vs,xml,flags=re.S);xml=re.sub(r'<triangles>.*?</triangles>',lambda _:ts,xml,flags=re.S)
        updates[meshname]=xml.encode()
    first,second=cfg.findall('plate')
    for instance in first.findall('model_instance'):
        if meta(instance)['object_id'].get('value') not in spec:first.remove(instance)
    for instance in second.findall('model_instance'):
        if meta(instance)['object_id'].get('value') in spec:first.append(instance)
    cfg.remove(second)
    assemble=cfg.find("assemble")
    if assemble is not None:cfg.remove(assemble)
    meta(first)['plater_name'].set('value','Optional explorer accessories')
    def obj(m):
        return m.group(0) if re.search(r'<object id="(\d+)"',m.group(0)).group(1) in spec else ''
    main=re.sub(r'<object id="\d+"[^>]*>.*?</object>',obj,main,flags=re.S)
    def item(m):
        tag=m.group(0);oid=re.search(r'objectid="(\d+)"',tag).group(1)
        if oid not in spec:return ''
        _,_,x,y=spec[oid];tf=re.search(r'transform="([^"]+)"',tag);v='1 0 0 0 1 0 0 0 1 '+f'{x} {y} {fmt(zhalf[oid])}'
        return tag[:tf.start(1)]+v+tag[tf.end(1):]
    main=re.sub(r'<item\b[^>]*?/>',item,main)
    updates['3D/3dmodel.model']=main.encode()
    updates['Metadata/model_settings.config']=E.tostring(cfg,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(dst,'w') as out:
        for entry in z.infolist():out.writestr(entry,updates.get(entry.filename,z.read(entry.filename)))
print(dst)
