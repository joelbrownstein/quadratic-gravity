"""Local steward commands. Space records do not change Atlassian access."""
import argparse
from datetime import date
import json
import os
from pathlib import Path
import tempfile
from bridge import SPACES, ROOT, roster


def update(path, action, name, spaces, role=None, interests=None):
    path = Path(path).expanduser().resolve()
    if path.is_relative_to(ROOT.parent):
        raise ValueError('Choose a private path outside the checkout')
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    people = json.loads(path.read_text()) if path.exists() else []
    person = next((p for p in people if p['name'].casefold() == name.strip().casefold()),None)
    if action == 'add':
        if person or not role or not interests:
            raise ValueError('Use a new display name, role and shareable interests')
        person = dict(name=name.strip(),role=role,interests=interests,joined=[],assigned=spaces,reviewed=None)
        people.append(person)
    elif not person:
        raise ValueError('Unknown display name')
    elif action == 'profile':
        if role:
            person['role'] = role
        if interests:
            person['interests'] = interests
    elif action == 'review':
        person['reviewed'] = date.today().isoformat()
    elif action in ('assign','join','leave') and spaces:
        for key in spaces:
            if action=='assign' and key in person['joined']:
                raise ValueError('Already joined')
            for column in ('joined','assigned'):
                if key in person[column]:
                    person[column].remove(key)
            if action!='leave':
                person['joined' if action=='join' else 'assigned'].append(key)
    else:
        raise ValueError('Supply space keys for assign, join or leave')
    if action!='review':
        person['reviewed']=None
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False) as f:
            temp = Path(f.name)
            json.dump(people,f,indent=2,ensure_ascii=False)
            f.write('\n')
        roster(temp)
        os.replace(temp,path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['add','profile','assign','join','leave','review'])
    parser.add_argument('name')
    parser.add_argument('spaces',nargs='*',metavar='KEY')
    parser.add_argument('--role')
    parser.add_argument('--interests')
    parser.add_argument('--file',default='~/.qg/members.json')
    a=parser.parse_args()
    if set(a.spaces)-SPACES.keys():
        parser.error('Unknown key. Choose from '+', '.join(SPACES))
    try:
        update(a.file,a.action,a.name,a.spaces,a.role,a.interests)
    except (KeyError,ValueError,OSError) as exc:
        parser.error(str(exc))
    print('Private register updated locally. Publish separately after review.')
