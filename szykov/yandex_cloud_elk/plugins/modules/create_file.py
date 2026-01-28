#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: create_file

short_description: Creates a text file on a remote host

version_added: "1.0.0"

description:
    - The module creates a text file with the specified contents in the specified path.
    - If the file already exists and its contents are different, the module will update it.

options:
    path:
        description: The full path to the file being created.
        required: true
        type: str
    content:
        description: The contents of the file.
        required: true
        type: str

author:
    - Sergey Zykov
'''

EXAMPLES = r'''

- name: Create a test file
  create_file:
    path: /tmp/test.txt
    content: "Hello World!"

- name: Create configuration file
  create_file:
    path: /etc/myapp/config.conf
    content: |
      server_host = localhost
      server_port = 8080
      debug = true
'''

RETURN = r'''
path:
    description: The path to the created/modified file.
    type: str
    returned: always
    sample: '/tmp/test.txt'
content:
    description: The contents of the file.
    type: str
    returned: always
    sample: 'Hello World!'
changed:
    description: A flag indicating whether the file has been modified.
    type: bool
    returned: always
    sample: true
'''

from ansible.module_utils.basic import AnsibleModule
import os


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path='',
        content=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    
    result['path'] = path
    result['content'] = content

    file_exists = os.path.exists(path)
    
    if module.check_mode:
        if not file_exists:
            result['changed'] = True
        else:
            try:
                with open(path, 'r') as f:
                    existing_content = f.read()
                if existing_content != content:
                    result['changed'] = True
            except Exception:
                result['changed'] = True
        module.exit_json(**result)

    changed = False
    
    if not file_exists:
        try:
            directory = os.path.dirname(path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            with open(path, 'w') as f:
                f.write(content)
            changed = True
        except Exception as e:
            module.fail_json(msg=f"Failed to create file: {str(e)}", **result)
    else:
        try:
            with open(path, 'r') as f:
                existing_content = f.read()
            
            if existing_content != content:
                with open(path, 'w') as f:
                    f.write(content)
                changed = True
        except Exception as e:
            module.fail_json(msg=f"Failed to read or update file: {str(e)}", **result)

    result['changed'] = changed
    
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()