-- Which devices are waiting for repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair' ORDER BY device_id;

-- How many open repairs are there by device type?
SELECT device_type, COUNT(*) AS open_repairs FROM devices WHERE status = 'Repair' GROUP BY device_type ORDER BY device_type;

-- Which spare devices could cover a repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Spare' ORDER BY device_id;
