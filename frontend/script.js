tsParticles.load("tsparticles", {
    fullScreen: {
        enable: true,
        zIndex: -10
    },

    particles: {
        number: {
            value: 80
        },

        color: {
            value: ["#00e5ff", "#5cff72", "#4d7cff"]
        },

        shape: {
            type: "circle"
        },

        opacity: {
            value: 0.4
        },

        size: {
            value: {
                min: 2,
                max: 6
            }
        },

        move: {
            enable: true,
            speed: 1.5,
            direction: "none",
            outModes: {
                default: "bounce"
            }
        },

        links: {
            enable: true,
            color: "#4cc9f0",
            distance: 150,
            opacity: 0.25
        }
    },

    interactivity: {

        events: {

            onHover: {

                enable: true,

                mode: "repulse"

            }

        },

        modes: {

            repulse: {

                distance: 120

            }

        }

    }
});