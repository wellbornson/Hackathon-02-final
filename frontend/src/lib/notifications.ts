export const requestNotificationPermission = async () => {
    if (!("Notification" in window)) {
        console.log("This browser does not support desktop notification");
        return;
    }

    if (Notification.permission === "granted") {
        return;
    }

    if (Notification.permission !== "denied") {
        await Notification.requestPermission();
    }
};

export const showNotification = (title: string, body?: string) => {
    if (Notification.permission === "granted") {
        new Notification(title, { body });
    }
};
