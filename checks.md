# Перевірка критеріїв приймання (FR-01)

Початковий стан заявки для кожного тесту: `status = "new"`, `technician_id = None`.

| AC | Вхідні дані | Очікуваний результат | Фактичний результат | Статус |
| :--- | :--- | :--- | :--- | :--- |
| **AC-01** | Заявка: `mode="remote"`;<br>Майстер: `id=101`, `active=True`, `mode="remote"` | Призначено: `technician_id=101`, `status="in_progress"` | `ok=True`, `technician_id=101`, `status="in_progress"`, повідомлення: «Майстра успішно призначено.» | **PASS** |
| **AC-02** | Заявка: `mode="onsite"`;<br>Майстер: `id=102`, `active=True`, `mode="both"` | Призначено: `technician_id=102`, `status="in_progress"` | `ok=True`, `technician_id=102`, `status="in_progress"`, повідомлення: «Майстра успішно призначено.» | **PASS** |
| **AC-03** | Заявка: `mode="onsite"`;<br>Майстер: `id=103`, `active=True`, `mode="remote"` | Відмова (невідповідність формату); заявка без змін (`technician_id=None`, `status="new"`) | `ok=False`, `technician_id=None`, `status="new"`, повідомлення: «Формат майстра (remote) не відповідає формату заявки (onsite).» | **PASS** |
| **AC-04** | Заявка: `mode="onsite"`;<br>Майстер: `id=104`, `active=False`, `mode="both"` | Відмова (майстер неактивний); заявка без змін (`technician_id=None`, `status="new"`) | `ok=False`, `technician_id=None`, `status="new"`, повідомлення: «Майстер неактивний.» | **PASS** |
