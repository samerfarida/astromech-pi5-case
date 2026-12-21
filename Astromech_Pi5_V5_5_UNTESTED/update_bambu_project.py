import zipfile, pathlib, re, struct, xml.etree.ElementTree as E
root=pathlib.Path('Astromech_Pi5_V5_5_UNTESTED');src=pathlib.Path('Astromech_Pi5_V5_4_UNTESTED/Astromech_Pi5_V5_4_H2C_PREP_UNTESTED.3mf');dst=root/'Astromech_Pi5_V5_5_H2C_PREP_UNTESTED.3mf'
def meta(obj): return {m.get('key'):m for m in obj.findall('metadata') if m.get('key')}
def fmt(v):return format(v,'.9g')
def mesh_stl(path):
 data=path.read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+n*50
 verts=[];indices={};triangles=[]
 for i in range(n):
  vals=struct.unpack_from('<12f',data,84+i*50);tri=[]
  for j in range(3):
   p=tuple(vals[3+j*3:6+j*3]);
   if p not in indices:indices[p]=len(verts);verts.append(p)
   tri.append(indices[p])
  triangles.append(tri)
 mins=[min(v[a] for v in verts) for a in range(3)];maxs=[max(v[a] for v in verts) for a in range(3)];centers=[(lo+hi)/2 for lo,hi in zip(mins,maxs)]
 vs='<vertices>\n'+''.join('     <vertex x="%s" y="%s" z="%s"/>\n'%tuple(fmt(v[i]-centers[i]) for i in range(3)) for v in verts)+'    </vertices>'
 ts='<triangles>\n'+''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(t) for t in triangles)+'    </triangles>'
 return vs,ts,n,centers,(maxs[2]-mins[2])/2
with zipfile.ZipFile(src) as z:
 cfg=E.fromstring(z.read('Metadata/model_settings.config'));main=z.read('3D/3dmodel.model').decode();r=E.fromstring(main);ns={'m':r.tag.split('}')[0][1:]};pns='http://schemas.microsoft.com/3dmanufacturing/production/2015/06';models={x.get('id'):x for x in r.findall('m:resources/m:object',ns)};updates={};zs={}
 for o in cfg.findall('object'):
  props=meta(o);stem=props['name'].get('value').removesuffix('_V5_4_UNTESTED.stl');path=root/'study_STLs'/f'{stem}_V5_5_UNTESTED.stl';vs,ts,n,cent,zhalf=mesh_stl(path);oid=o.get('id');part=o.find('part');comp=models[oid].find('m:components/m:component',ns);meshname=comp.get('{'+pns+'}path').lstrip('/');xml=z.read(meshname).decode();xml,nv=re.subn(r'<vertices>.*?</vertices>',lambda _:vs,xml,flags=re.S);assert nv==1;xml,nt=re.subn(r'<triangles>.*?</triangles>',lambda _:ts,xml,flags=re.S);assert nt==1
  updates[meshname]=xml.encode();zs[oid]=zhalf;props['name'].set('value',path.name);pm=meta(part)
  if stem=='Stand':
   for k,v in {'enable_support':'1','support_type':'normal(auto)','support_on_build_plate_only':'0','support_critical_regions_only':'0'}.items():
    if k in props:props[k].set('value',v)
    else:E.SubElement(o,'metadata',{'key':k,'value':v})
  for key in ('name','source_file'):
   if key in pm:pm[key].set('value',path.name)
  for i,axis in enumerate('xyz'):
   pm['source_offset_'+axis].set('value',fmt(cent[i]))
  part.find('mesh_stat').set('face_count',str(n));
  for m in o.findall('metadata'):
   if 'face_count' in m.attrib:m.set('face_count',str(n))
  print(stem, 'faces',n,'filament',props['extruder'].get('value'),'support',props.get('enable_support').get('value') if props.get('enable_support') is not None else '0')
 def item(match):
  tag=match.group(0);oid=re.search(r'objectid="(\d+)"',tag).group(1);transform=re.search(r'transform="([^"]+)"',tag);vals=transform.group(1).split();vals[11]=fmt(zs[oid]);return tag[:transform.start(1)]+' '.join(vals)+tag[transform.end(1):]
 main=re.sub(r'<item\b[^>]*?/>',item,main);updates['3D/3dmodel.model']=main.encode();updates['Metadata/model_settings.config']=E.tostring(cfg,encoding='utf-8',xml_declaration=True)
 with zipfile.ZipFile(dst,'w') as out:
  for entry in z.infolist():out.writestr(entry,updates.get(entry.filename,z.read(entry.filename)))
 print('prepared',dst)
