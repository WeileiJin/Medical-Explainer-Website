
#include "httplib.h"
#include <iostream>

int main() {

    // Create an HTTP server
    httplib::Server server;

    // Serve the website files from the public folder
    server.set_mount_point("/", "./public");

    // Create a simple API endpoint
    server.Get("/api/hello", [](const httplib::Request& req,
                                httplib::Response& res) 
{

        res.set_content(
            "Hello from MedExplain C++ Backend!",
            "text/plain"
        );

    });
    
server.Post("/api/simplify",
    [](const httplib::Request& req,
       httplib::Response& res) {

        // Create a client to communicate with Python
        httplib::Client ai("127.0.0.1", 5001);

// // Allow Gemini enough time to generate a response
// ai.set_connection_timeout(5, 0);
// ai.set_read_timeout(120, 0);
        // Forward the user's text to Python
        auto result = ai.Post(
            "/simplify",
            req.body,
            "text/plain"
        );

        // Check whether Python responded
        if (!result) {
            res.status = 502;
            res.set_content(
                "Cannot connect to AI server.",
                "text/plain"
            );
            return;
        }

        // Return Gemini's response to the website
        res.status = result->status;

        res.set_content(
            result->body,
            "text/plain"
        );

    }
);


    // Start the server
    std::cout << "MedExplain is running at "
              << "http://localhost:8080" << std::endl;

    server.listen("0.0.0.0", 8080);

    return 0;
}
