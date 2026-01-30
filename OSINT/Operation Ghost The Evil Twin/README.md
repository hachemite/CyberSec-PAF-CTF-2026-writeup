**Title:** Operation Ghost: The Evil Twin
**Difficulty:** Medium/Hard

> **Description:** Investigation of "The Ghost"
>
> **Intel Report:**
> The Ghost is stealing Wi-Fi from a business located directly **behind** his safehouse to avoid tracking.
>
> We captured `evidence_C_back_view.jpg` from his kitchen window. It shows the building he is targeting. The text on the sign was too blurry to read, but our analysts believe it is a **private medical or health practice**.
>
> **Mission:**
Identify the business at that corner.
>
> **Flag:** The **Landline Phone Number** of that business. (Format: `SECOPS{0xxxxxxxxx}`).

---



### **WriteUpp**

1.  **GPS:** They find the safehouse on **Avenue Mohammed VI**.
2.  **Logic:** The prompt says "Directly behind." They look at the map for the streets parallel to the avenue (Rue Antaki).
3.  **Pattern Matching:**
    * *Student:* "I'm looking for a Y-intersection."
    * *Student:* "I'm looking for a building with white rounded balconies."
4.  **Discovery:** They scan the map and find the corner of *Rue Antaki* and *Rue Mouatamid Ben Abbad*. It matches the Y-shape perfectly.
5.  **Identification:** They click the icons on that corner. They see "LM Dental Center."
    * *Student:* "The prompt said 'Medical or Health practice'. This is a Dentist. Matches!"
6.  **Flag:** They grab the phone number `05393-73734`.

---