# Steps

1. Provision the new cluster. Waits on: nothing.
2. Write sessions to both clusters. Waits on: 1.
3. Copy the existing sessions to the new cluster. Waits on: 1.
4. Read from the new cluster. Waits on: 2 and 3.
5. Load test at peak. Waits on: 4, and on the operations team's window, booked for Thursday.
6. Stop writing to the old cluster. Waits on: 5.
7. Remove the old cluster. Waits on: 6, and on 30 days without a read from the old cluster.
