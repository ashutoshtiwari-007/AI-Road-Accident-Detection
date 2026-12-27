from ultralytics import YOLO
import cv2
import math
import datetime
import os
import winsound
import threading
import tkinter as tk
from PIL import Image, ImageTk


# ==================================================
# LOAD YOLO MODEL
# ==================================================
model = YOLO("yolo11n.pt")


# ==================================================
# OPEN WEBCAM
# ==================================================
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("❌ Camera open nahi ho raha!")
    exit()


# ==================================================
# CREATE ACCIDENT FOLDER
# ==================================================
os.makedirs("accidents", exist_ok=True)


# ==================================================
# CAMERA LOCATION
# ==================================================
camera_location = "Government polytechnic Gaya Campus"


# ==================================================
# VARIABLES
# ==================================================
previous_positions = {}

accident_confirm_counter = 0
cooldown = 0

accident_alert = False
alert_counter = 0

vehicle_count = 0

accident_number = 0
accident_saved = False


# ==================================================
# FIND NEXT ACCIDENT NUMBER
# ==================================================
existing_files = os.listdir("accidents")

for file in existing_files:

    if file.startswith("accident_") and file.endswith(".jpg"):

        try:

            number = int(
                file.replace(
                    "accident_", ""
                ).replace(
                    ".jpg", ""
                )
            )

            if number > accident_number:
                accident_number = number

        except:
            pass


# ==================================================
# MAIN WINDOW
# ==================================================
window = tk.Tk()

window.title(
    "AI Road Accident Detection & Emergency Response System"
)

window.geometry("1200x750")

window.configure(bg="#eeeeee")


# ==================================================
# TITLE
# ==================================================
title = tk.Label(
    window,
    text="AI-Based Road Accident Detection & Emergency Response System",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)

title.pack(pady=10)


# ==================================================
# MAIN FRAME
# ==================================================
main_frame = tk.Frame(
    window,
    bg="#eeeeee"
)

main_frame.pack(fill="both", expand=True)


# ==================================================
# CAMERA FRAME
# ==================================================
camera_frame = tk.Frame(
    main_frame,
    bg="black"
)

camera_frame.pack(
    side="left",
    padx=15,
    pady=15
)


camera_label = tk.Label(
    camera_frame,
    bg="black"
)

camera_label.pack()


# ==================================================
# INFORMATION FRAME
# ==================================================
info_frame = tk.Frame(
    main_frame,
    bg="#eeeeee",
    width=350
)

info_frame.pack(
    side="right",
    fill="y",
    padx=20,
    pady=20
)


# ==================================================
# LIVE CAMERA STATUS
# ==================================================
live_label = tk.Label(
    info_frame,
    text="🎥 LIVE CAMERA: ACTIVE",
    font=("Arial", 15, "bold"),
    bg="#eeeeee"
)

live_label.pack(pady=15)


# ==================================================
# VEHICLE COUNT
# ==================================================
vehicle_label = tk.Label(
    info_frame,
    text="🚗 Vehicles Detected: 0",
    font=("Arial", 14),
    bg="#eeeeee"
)

vehicle_label.pack(pady=10)


# ==================================================
# ACCIDENT STATUS
# ==================================================
accident_label = tk.Label(
    info_frame,
    text="🟢 ACCIDENT STATUS: NORMAL",
    font=("Arial", 15, "bold"),
    fg="green",
    bg="#eeeeee"
)

accident_label.pack(pady=15)


# ==================================================
# LOCATION
# ==================================================
location_label = tk.Label(
    info_frame,
    text="📍 Location:\nGovernment Polytechnic Gaya Campus",
    font=("Arial", 13),
    bg="#eeeeee"
)

location_label.pack(pady=10)


# ==================================================
# ALERT STATUS
# ==================================================
alert_label = tk.Label(
    info_frame,
    text="📢 Emergency Alert: INACTIVE",
    font=("Arial", 14, "bold"),
    fg="green",
    bg="#eeeeee"
)

alert_label.pack(pady=10)


# ==================================================
# DATE/TIME
# ==================================================
time_label = tk.Label(
    info_frame,
    text="🕒 Date/Time: --",
    font=("Arial", 13),
    bg="#eeeeee"
)

time_label.pack(pady=10)


# ==================================================
# LOG STATUS
# ==================================================
log_label = tk.Label(
    info_frame,
    text="📄 Emergency Log: Ready",
    font=("Arial", 12),
    bg="#eeeeee"
)

log_label.pack(pady=10)


# ==================================================
# ALARM FUNCTION
# ==================================================
def play_alarm():

    for i in range(5):

        winsound.Beep(
            1200,
            300
        )

        winsound.Beep(
            800,
            300
        )


# ==================================================
# EMERGENCY ALERT FUNCTION
# ==================================================
def generate_emergency_alert(frame):

    global accident_number
    global accident_saved

    if accident_saved:
        return

    accident_saved = True

    accident_number += 1

    # Current date/time
    now = datetime.datetime.now()

    date_string = now.strftime(
        "%d-%m-%Y"
    )

    time_string = now.strftime(
        "%H:%M:%S"
    )

    # ==================================================
    # SAVE IMAGE
    # ==================================================
    image_filename = (
        f"accidents/"
        f"accident_{accident_number}.jpg"
    )

    cv2.imwrite(
        image_filename,
        frame
    )


    # ==================================================
    # EMERGENCY MESSAGE
    # ==================================================
    emergency_message = (
        "🚨 EMERGENCY ALERT 🚨\n"
        "Possible road accident detected.\n"
        f"Date: {date_string}\n"
        f"Time: {time_string}\n"
        f"Location: {camera_location}\n"
        "Status: Immediate attention required.\n"
        f"Evidence Image: {image_filename}\n"
    )


    # ==================================================
    # SAVE ALERT
    # ==================================================
    alert_filename = (
        "accidents/"
        "emergency_alert.txt"
    )

    with open(
        alert_filename,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            emergency_message
        )


    # ==================================================
    # SAVE LOG
    # ==================================================
    log_filename = (
        "accidents/"
        "emergency_log.txt"
    )

    with open(
        log_filename,
        "a",
        encoding="utf-8"
    ) as log_file:

        log_file.write(
            "\n====================================\n"
        )

        log_file.write(
            "🚨 ACCIDENT ALERT\n"
        )

        log_file.write(
            f"Date: {date_string}\n"
        )

        log_file.write(
            f"Time: {time_string}\n"
        )

        log_file.write(
            f"Location: {camera_location}\n"
        )

        log_file.write(
            "Status: Possible Accident Detected\n"
        )

        log_file.write(
            f"Image: {image_filename}\n"
        )

        log_file.write(
            "Emergency Alert Generated: YES\n"
        )

        log_file.write(
            "====================================\n"
        )


    # ==================================================
    # UPDATE DASHBOARD
    # ==================================================
    accident_label.config(
        text="🚨 ACCIDENT DETECTED!",
        fg="red"
    )

    alert_label.config(
        text="📢 Emergency Alert: ACTIVE",
        fg="red"
    )

    time_label.config(
        text=f"🕒 Date/Time:\n{date_string} {time_string}"
    )

    log_label.config(
        text="📄 Emergency Log: UPDATED",
        fg="red"
    )


    print()
    print("====================================")
    print("🚨 POSSIBLE ACCIDENT DETECTED!")
    print("====================================")
    print(
        "📸 Accident image saved:",
        image_filename
    )
    print(
        "🕒 Accident Time:",
        time_string
    )
    print(
        "📍 Location:",
        camera_location
    )
    print(
        "📢 Emergency alert generated!"
    )
    print(
        "📄 Emergency log:",
        log_filename
    )


    # ==================================================
    # SOUND ALARM
    # ==================================================
    threading.Thread(
        target=play_alarm,
        daemon=True
    ).start()


# ==================================================
# TEST ALERT BUTTON
# ==================================================
def test_alert():

    ret, frame = camera.read()

    if ret:

        generate_emergency_alert(
            frame
        )


test_button = tk.Button(
    info_frame,
    text="🚨 TEST EMERGENCY ALERT",
    font=("Arial", 13, "bold"),
    command=test_alert
)

test_button.pack(
    pady=20
)


# ==================================================
# UPDATE CAMERA
# ==================================================
def update_camera():

    global previous_positions
    global accident_confirm_counter
    global cooldown
    global accident_alert
    global alert_counter
    global vehicle_count
    global accident_saved


    # ==================================================
    # READ CAMERA
    # ==================================================
    ret, frame = camera.read()

    if not ret:

        live_label.config(
            text="❌ CAMERA ERROR",
            fg="red"
        )

        return


    # ==================================================
    # YOLO TRACKING
    # ==================================================
    results = model.track(
        frame,
        persist=True,
        classes=[2, 3, 5, 7],
        verbose=False
    )

    result = results[0]

    annotated_frame = result.plot()


    # ==================================================
    # RESET ACCIDENT FLAG
    # ==================================================
    accident_found = False


    # ==================================================
    # VEHICLE DETECTION
    # ==================================================
    if result.boxes.id is not None:

        boxes = result.boxes.xyxy.cpu().numpy()

        ids = result.boxes.id.cpu().numpy().astype(int)

        vehicle_count = len(ids)


        current_positions = {}

        current_boxes = {}


        # ==================================================
        # STORE VEHICLE DATA
        # ==================================================
        for box, vehicle_id in zip(
            boxes,
            ids
        ):

            x1, y1, x2, y2 = box

            cx = int(
                (x1 + x2) / 2
            )

            cy = int(
                (y1 + y2) / 2
            )

            current_positions[
                vehicle_id
            ] = (
                cx,
                cy
            )

            current_boxes[
                vehicle_id
            ] = (
                x1,
                y1,
                x2,
                y2
            )


        vehicle_ids = list(
            current_positions.keys()
        )


        # ==================================================
        # CHECK VEHICLE PAIRS
        # ==================================================
        for i in range(
            len(vehicle_ids)
        ):

            for j in range(
                i + 1,
                len(vehicle_ids)
            ):

                id1 = vehicle_ids[i]

                id2 = vehicle_ids[j]


                cx1, cy1 = current_positions[id1]

                cx2, cy2 = current_positions[id2]


                # ==================================================
                # CURRENT DISTANCE
                # ==================================================
                distance = math.sqrt(
                    (cx2 - cx1) ** 2 +
                    (cy2 - cy1) ** 2
                )


                # ==================================================
                # PREVIOUS DISTANCE
                # ==================================================
                distance_change = 0


                if (
                    id1 in previous_positions
                    and
                    id2 in previous_positions
                ):

                    px1, py1 = previous_positions[id1]

                    px2, py2 = previous_positions[id2]


                    previous_distance = math.sqrt(
                        (px2 - px1) ** 2 +
                        (py2 - py1) ** 2
                    )


                    distance_change = (
                        previous_distance -
                        distance
                    )


                # ==================================================
                # BOUNDING BOX
                # ==================================================
                ax1, ay1, ax2, ay2 = current_boxes[id1]

                bx1, by1, bx2, by2 = current_boxes[id2]


                overlap_x = max(
                    0,
                    min(ax2, bx2) -
                    max(ax1, bx1)
                )


                overlap_y = max(
                    0,
                    min(ay2, by2) -
                    max(ay1, by1)
                )


                overlap_area = (
                    overlap_x *
                    overlap_y
                )


                area1 = max(
                    1,
                    (ax2 - ax1) *
                    (ay2 - ay1)
                )


                area2 = max(
                    1,
                    (bx2 - bx1) *
                    (by2 - by1)
                )


                smaller_area = min(
                    area1,
                    area2
                )


                overlap_ratio = (
                    overlap_area /
                    smaller_area
                )


                # ==================================================
                # ACCIDENT CONDITIONS
                # ==================================================
                close_vehicle = (
                    distance < 150
                )

                approaching = (
                    distance_change > 2
                )

                overlapping = (
                    overlap_ratio > 0.05
                )


                # ==================================================
                # POSSIBLE ACCIDENT
                # ==================================================
                if (
                    close_vehicle
                    and
                    (
                        approaching
                        or
                        overlapping
                    )
                ):

                    accident_found = True


        # ==================================================
        # CONFIRM ACCIDENT
        # ==================================================
        if (
            accident_found
            and
            cooldown == 0
        ):

            accident_confirm_counter += 1

        else:

            accident_confirm_counter = 0


        # ==================================================
        # ACCIDENT CONFIRMED
        # ==================================================
        if (
            accident_confirm_counter >= 2
            and
            cooldown == 0
        ):

            accident_alert = True

            alert_counter = 100


            # Generate emergency alert
            generate_emergency_alert(
                annotated_frame
            )


            accident_confirm_counter = 0

            cooldown = 180


        # ==================================================
        # UPDATE POSITIONS
        # ==================================================
        previous_positions = (
            current_positions.copy()
        )


    else:

        vehicle_count = 0


    # ==================================================
    # COOLDOWN
    # ==================================================
    if cooldown > 0:

        cooldown -= 1


    # ==================================================
    # UPDATE VEHICLE COUNT
    # ==================================================
    vehicle_label.config(
        text=f"🚗 Vehicles Detected: {vehicle_count}"
    )


    # ==================================================
    # ACCIDENT STATUS
    # ==================================================
    if alert_counter > 0:

        accident_label.config(
            text="🚨 ACCIDENT DETECTED!",
            fg="red"
        )

        alert_label.config(
            text="📢 Emergency Alert: ACTIVE",
            fg="red"
        )

        alert_counter -= 1

    else:

        accident_label.config(
            text="🟢 ACCIDENT STATUS: NORMAL",
            fg="green"
        )


    # ==================================================
    # CAMERA TIME
    # ==================================================
    current_time = datetime.datetime.now()

    time_label.config(
        text=
        "🕒 Date/Time:\n"
        +
        current_time.strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    )


    # ==================================================
    # CONVERT FRAME
    # ==================================================
    frame_rgb = cv2.cvtColor(
        annotated_frame,
        cv2.COLOR_BGR2RGB
    )


    image = Image.fromarray(
        frame_rgb
    )


    image = image.resize(
        (760, 520)
    )


    photo = ImageTk.PhotoImage(
        image=image
    )


    camera_label.config(
        image=photo
    )

    camera_label.image = photo


    # ==================================================
    # NEXT FRAME
    # ==================================================
    window.after(
        10,
        update_camera
    )


# ==================================================
# CLOSE APPLICATION
# ==================================================
def close_application():

    camera.release()

    window.destroy()


window.protocol(
    "WM_DELETE_WINDOW",
    close_application
)


# ==================================================
# START CAMERA
# ==================================================
update_camera()


# ==================================================
# START GUI
# ==================================================q
window.mainloop()