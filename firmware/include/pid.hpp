
# pragma once

class PID{
    private:
        double kp;
        double kd;
        double ki;
        double integral = 0.0;
        double min_effort;
        double max_effort;
    
    public:
        explicit PID(double pro_gain, double der_gain, double int_gain,
            double min_effort = -3.0, double max_effort = 3.0);

        double compute(double target, double position, double velocity, double dt);

        void reset();

};