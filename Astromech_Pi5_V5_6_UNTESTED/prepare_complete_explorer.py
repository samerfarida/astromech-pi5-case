"""Combine the calibrated case and all nine cosmetic accessories in four H2C plates."""
from pathlib import Path
from zipfile import ZipFile
import json
import re
import uuid
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
CORE = ROOT / 'Astromech_Pi5_V5_6_H2C_CASE_ONLY_PREP_UNTESTED.3mf'
DETAIL = ROOT / 'Optional_Explorer_H2C_PREP_UNTESTED.3mf'
OUTPUT = ROOT / 'Astromech_Pi5_V5_6_H2C_COMPLETE_4COLOR_PREP_UNTESTED.3mf'
OFFSET = 20
PLATE_X_OFFSET = 0
PLATE_4_X_OFFSET = 363
PLATE_Y_OFFSET = -352

def metadata(element):
    return {m.get('key'): m for m in element.findall('metadata') if m.get('key')}

def new_uuid(old):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'astromech-v56-complete-detail:' + old))

def remap_uuid(xml):
    return re.sub(r'p:UUID="([^"]+)"', lambda m: 'p:UUID="' + new_uuid(m[1]) + '"', xml)

with ZipFile(CORE) as core, ZipFile(DETAIL) as detail:
    cfg = ET.fromstring(core.read('Metadata/model_settings.config'))
    additional = ET.fromstring(detail.read('Metadata/model_settings.config'))
    gray_ids = set()
    for obj in additional.findall('object'):
        obj.set('id', str(int(obj.get('id')) + OFFSET))
        props = metadata(obj)
        name = props['name'].get('value')
        # Metallic-gray antenna shafts and face stripe; orange utility panels,
        # knee inserts and toe treads. All other colors follow the core project.
        if name.startswith(('Antenna_', 'Upper_Face_Accent')):
            props['extruder'].set('value', '6')
            gray_ids.add(obj.get('id'))
        for part in obj.findall('part'):
            part.set('id', str(int(part.get('id')) + OFFSET))
            if part.get('uuid'): part.set('uuid', new_uuid(part.get('uuid')))
        cfg.insert(len(cfg.findall('object')), obj)
    plate = additional.find('plate')
    pmeta = metadata(plate)
    pmeta['plater_id'].set('value', '3')
    pmeta['plater_name'].set('value', 'Orange explorer details')
    for key in ['thumbnail_file', 'thumbnail_no_light_file', 'top_file', 'pick_file']:
        pmeta[key].set('value', pmeta[key].get('value').replace('_1.png', '_3.png'))
    for instance in plate.findall('model_instance'):
        props = metadata(instance)
        props['object_id'].set('value', str(int(props['object_id'].get('value')) + OFFSET))
        props['identify_id'].set('value', str(int(props['identify_id'].get('value')) + 10000))
    gray_plate = ET.fromstring(ET.tostring(plate))
    gray_meta = metadata(gray_plate)
    gray_meta['plater_id'].set('value', '4')
    gray_meta['plater_name'].set('value', 'Gray explorer details')
    for key in ['thumbnail_file', 'thumbnail_no_light_file', 'top_file', 'pick_file']:
        gray_meta[key].set('value', gray_meta[key].get('value').replace('_3.png', '_4.png'))
    for instance in plate.findall('model_instance'):
        if metadata(instance)['object_id'].get('value') in gray_ids: plate.remove(instance)
    for instance in gray_plate.findall('model_instance'):
        if metadata(instance)['object_id'].get('value') not in gray_ids: gray_plate.remove(instance)
    cfg.append(plate)
    cfg.append(gray_plate)
    assert len(cfg.findall('object')) == 17 and len(cfg.findall('plate')) == 4
    core_model = core.read('3D/3dmodel.model').decode()
    detail_model = detail.read('3D/3dmodel.model').decode()
    objects = re.findall(r'<object id="\d+"[^>]*>.*?</object>', detail_model, re.S)
    items = re.findall(r'<item\b[^>]*/>', detail_model)
    def remap_ids(xml):
        xml = re.sub(r'\b(id|objectid)="(\d+)"', lambda m: f'{m[1]}="{int(m[2])+OFFSET}"', xml)
        xml = re.sub(r'/3D/Objects/object_(\d+)\.model', lambda m: f'/3D/Objects/object_{int(m[1])+10}.model', xml)
        return remap_uuid(xml)
    def offset_item(xml):
        xml = remap_ids(xml)
        object_id = re.search(r'objectid="(\d+)"',xml)[1]
        def move(m):
            values=m[1].split()
            values[9]=str(float(values[9])+(PLATE_4_X_OFFSET if object_id in gray_ids else PLATE_X_OFFSET))
            values[10]=str(float(values[10])+PLATE_Y_OFFSET)
            return 'transform="'+' '.join(values)+'"'
        return re.sub(r'transform="([^"]+)"', move, xml)
    core_model=core_model.replace('</resources>', '\n'.join(map(remap_ids,objects))+'\n </resources>')
    core_model=core_model.replace('</build>', '\n'.join(map(offset_item,items))+'\n </build>')
    relationships=core.read('3D/_rels/3dmodel.model.rels').decode()
    extra_rel=detail.read('3D/_rels/3dmodel.model.rels').decode()
    lines=re.findall(r'<Relationship\s[^>]*/>',extra_rel)
    lines=[re.sub(r'object_(\d+)\.model',lambda m:f'object_{int(m[1])+10}.model',line) for line in lines]
    lines=[re.sub(r'Id="rel-(\d+)"',lambda m:f'Id="rel-{int(m[1])+10}"',line) for line in lines]
    relationships=relationships.replace('</Relationships>','\n'.join(lines)+'\n</Relationships>')
    sequence=json.loads(core.read('Metadata/filament_sequence.json'))
    sequence['plate_3']=json.loads(detail.read('Metadata/filament_sequence.json'))['plate_1']
    sequence['plate_4']=sequence['plate_3']
    edits={'3D/3dmodel.model':core_model.encode(),'3D/_rels/3dmodel.model.rels':relationships.encode(),'Metadata/model_settings.config':ET.tostring(cfg,encoding='utf-8',xml_declaration=True),'Metadata/filament_sequence.json':json.dumps(sequence).encode()}
    with ZipFile(OUTPUT,'w') as out:
        for entry in core.infolist():
            out.writestr(entry,edits.get(entry.filename,core.read(entry.filename)))
        for name in detail.namelist():
            if re.fullmatch(r'3D/Objects/object_\d+\.model',name):
                new_name=re.sub(r'object_(\d+)\.model',lambda m:f'object_{int(m[1])+10}.model',name)
                out.writestr(new_name,remap_ids(detail.read(name).decode()).encode())
            elif re.fullmatch(r'Metadata/(plate_1(?:_small)?|plate_no_light_1|top_1|pick_1)\.png',name):
                out.writestr(name.replace('_1','_3'),detail.read(name))
                out.writestr(name.replace('_1','_4'),detail.read(name))
print(OUTPUT)
