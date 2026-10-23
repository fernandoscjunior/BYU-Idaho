const mongoose = require("mongoose");

const initConnection = (callback) => {
    mongoose.connect(process.env.MONGODB_CONNECTION_STRING);
    var db = mongoose.connection;
    db.on("error", (err) => {
        console.error("Failed to connect to MongoDB");
        process.exit(1);
    });

    db.once("open", () => {
        callback();
    });
};

module.exports = { initConnection };
