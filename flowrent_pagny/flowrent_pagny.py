import sys
import json
import hashlib


def exec_task(tasks_dict, task_id, input_data, memo):
    if task_id in memo and memo[task_id]['input'] == input_data:
        return memo[task_id]['hash']

    task = tasks_dict[task_id]

    if task['task_type'] == 'primitive':
        result = primitive_task(input_data)
    elif task['task_type'] == 'workflow':
        hashes = [exec_task(tasks_dict, sub_task_id, input_data, memo)
                  for sub_task_id in task.get('tasks', [])]

        if not hashes:
            result = hashlib.md5(b'').digest()
        else:
            concat_bytes = b''.join(hashes)
            result = hashlib.md5(concat_bytes).digest()
    else:
        raise ValueError(f"Type de tâche inconnu : {task['task_type']}")

    memo[task_id] = {'input': input_data, 'hash': result}
    return result


def primitive_task(input_data):
    return hashlib.md5(input_data.encode('utf-8')).digest()


def main():
    if len(sys.argv) < 3:
        print('Erreur : veuillez fournir les chemins des fichiers JSON.')
        sys.exit(1)

    tasks_list = json.loads(sys.argv[1])
    workflow_list = json.loads(sys.argv[2])

    tasks_dict = {task['id']: task for task in tasks_list}
    memo = {}
    results = []

    try:
        results = [exec_task(tasks_dict, workflow['workflow_id'],
                         workflow['input'], memo).hex() for workflow in workflow_list]
    except Exception as e:
        print(e)

    print(json.dumps(results))


if __name__ == '__main__':
    main()
