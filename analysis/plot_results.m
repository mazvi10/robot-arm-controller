% restart
close all; clear; clc;

% file path
script_dir = fileparts(mfilename('fullpath'));
repo_root = fileparts(script_dir);
output_dir = fullfile(repo_root,'experiments','dual_joint_tracking');
filename = fullfile(output_dir,'dual_joint_tracking.csv');

% read data
tab = readtable(filename);
t = tab.time_s;

joints = {'shoulder','elbow'};

for i = 1:length(joints)

    joint = joints{i};

    % extract data
    target = tab.([joint '_target_rad']);
    pos = tab.([joint '_position_rad']);
    vel = tab.([joint '_velocity_rad_s']);
    torque = tab.([joint '_torque_Nm']);
    err = target - pos;


    % plot position
    figure;
    subplot(4,1,1);
    plot(t,target,'--','LineWidth',1.6);
    hold on; grid on;
    plot(t,pos,'-','LineWidth',1.6);
    ylabel('\bfPosition [rad]');
    title('\bfPosition Tracking');
    legend('Target','Actual');


    % plot error
    subplot(4,1,2);
    plot(t,err,'LineWidth',1.6);
    hold on; grid on;
    yline(0,'--');
    ylabel('\bfError [rad]');
    title('\bf Tracking Error');


    % plot velocity
    subplot(4,1,3);
    plot(t,vel,'LineWidth',1.6);
    grid on;
    ylabel('\bfVelocity [rad/s]');
    title('\bf Angular Velocity');


    % plot torque
    subplot(4,1,4);
    plot(t,torque,'LineWidth',1.6);
    grid on;
    xlabel('\bfTime [s]');
    ylabel('\bfTorque [Nm]');
    title('\bf Commanded Torque');

    sgtitle(joint);

    % save figure
    exportgraphics(gcf,fullfile(output_dir,[joint '_tracking.png']), ...
        'Resolution',300);


    % calculate error
    final_error = abs(err(end));
    percent_error = 100*final_error/abs(target(end));
    rmse_tracking = rmse(target,pos);
    peak_torque = max(abs(torque));


    % calculate step response
    if t(1)>0
        info = stepinfo([0;pos],[0;t],target(end));
    else
        info = stepinfo(pos,t,target(end));
    end


    % display results
    fprintf('\n%s Performance\n',joint);
    fprintf('Target position: %.4f rad\n',target(end));
    fprintf('Final position: %.4f rad\n',pos(end));
    fprintf('Final error: %.4f rad\n',final_error);
    fprintf('Percentage error: %.4f %%\n',percent_error);
    fprintf('RMSE: %.4f rad\n',rmse_tracking);
    fprintf('Peak torque: %.4f Nm\n',peak_torque);
    fprintf('Rise time: %.4f s\n',info.RiseTime);
    fprintf('Settling time: %.4f s\n',info.SettlingTime);
    fprintf('Overshoot: %.4f %%\n',info.Overshoot);

end