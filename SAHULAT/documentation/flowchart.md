# Flowcharts

## Overall workflow
```mermaid
flowchart TD
A[Open app] --> B[Landing page]
B --> C{Logged in?}
C -- No --> D[Signup or Login]
D --> E{Valid?}
E -- No --> D
E -- Yes --> F[Dashboard]
C -- Yes --> F
F --> G[Services]
F --> H[New Booking]
F --> I[My Bookings]
F --> J[Profile]
H --> I
I --> K[Cancel or Reschedule]
J --> L[Logout]
L --> B
```

## Booking and pricing
```mermaid
flowchart TD
A[Select service] --> B[Select area]
B --> C[Hub and distance found]
C --> D[Enter description, difficulty, hours, extras]
D --> E{Inputs valid?}
E -- No --> D
E -- Yes --> F[Calculate labour, travel, extras]
F --> G[Show breakdown]
G --> H[Pick date and time]
H --> I{Future slot?}
I -- No --> H
I -- Yes --> J[Confirm booking]
J --> K[Recalculate price, create booking ID]
K --> L[Save to bookings.json, status Pending]
```

## Cancellation and rescheduling
```mermaid
flowchart TD
A[My Bookings] --> B{Booking belongs to user?}
B -- No --> X[Access denied]
B -- Yes --> C{Status Pending?}
C -- No --> Y[Action not allowed]
C -- Yes --> D{Cancel or Reschedule}
D -- Cancel --> E{More than 2 hours before?}
E -- Yes --> F[Fee Rs. 0]
E -- No --> G[Fee 10 percent of total]
F --> H[Confirm, status Cancelled, save]
G --> H
D -- Reschedule --> I[Pick new date and time]
I --> J{Future and valid?}
J -- No --> I
J -- Yes --> K[Update booking, save]
```
