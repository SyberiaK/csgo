#!/usr/bin/env python
from enum import EnumMeta
import re
from keyword import kwlist

from google.protobuf.internal.enum_type_wrapper import EnumTypeWrapper

from csgo import common_enums

kwlist = set(kwlist)

_proto_modules = ['gcsystemmsgs_pb2',
                  'gcsdk_gcmessages_pb2',
                  'cstrike15_gcmessages_pb2',
                  'econ_gcmessages_pb2']

_proto_module = __import__('csgo.protobufs', globals(), locals(), _proto_modules, 0)


classes = {}

for name in _proto_modules:
    proto = getattr(_proto_module, name)

    for class_name, value in proto.__dict__.items():
        if not isinstance(value, EnumTypeWrapper) or hasattr(common_enums, class_name):
            continue

        attrs_starting_with_number = False
        attrs = {}

        for ikey, ivalue in value.items():
            ikey = re.sub(r'^(k_)?(%s_)?' % class_name, '', ikey)
            attrs[ikey] = ivalue

            if ikey[0].isdigit() or ikey in kwlist:
                attrs_starting_with_number = True

        classes[class_name] = attrs, attrs_starting_with_number


with open('csgo/proto_enums.py', 'w') as f:
    print('from enum import IntEnum\n\n', file=f)

    print('__all__ = [', end='', file=f)

    for i, class_name in enumerate(sorted(classes, key=lambda x: x.lower())):
        if i == 0:
            print(f"'{class_name}',", end='', file=f)
        else:
            print(f"\n           '{class_name}',", end='', file=f)

    print(']', file=f)

    for class_name, (attrs, attrs_starting_with_number) in sorted(classes.items(), key=lambda x: x[0].lower()):
        if attrs_starting_with_number:
            print(f'\n\n{class_name} = IntEnum({class_name!r}, {{', file=f)
            for ikey, ivalue in attrs.items():
                print(f'    {ikey!r}: {ivalue!r},', file=f)
            print('})', file=f)
        else:
            print(f'\n\nclass {class_name}(IntEnum):', file=f)
            for ikey, ivalue in sorted(attrs.items(), key=lambda y: y[1]):
                print(f'    {ikey} = {ivalue}', file=f)
