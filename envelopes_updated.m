close all
clear

% to determine max shear and bending moments under moving load of whatever
% N

y_bar = 41.43; % mm
I = 418352.209; % mm^4

axle_offsets = [0, 176, 340, 516, 680, 856];

L = 1200; % length of the beam
s_values = 0:1:L + axle_offsets(end); 
num_locations = length(s_values); % number of locations along the beam
% array with all x values across the beam of length L
x = 0:1:L; % mm


% if P is the lightest freight car load


P_axle_1 = [67.5, 67.5, 67.5, 67.5, 91, 91];

[max_shear_1, max_moment_1, V_env_1, M_env_1, max_shear_x_location, max_moment_x_location, max_shear_s_location, max_moment_s_location] = sweep(P_axle_1, axle_offsets, x, L, s_values);

fprintf('max shear = %.1f N at %.1f, max moment = %.1f N*mm\n at %.1f', max_shear_1, max_shear_x_location, max_moment_1, max_moment_x_location);


% plot bending moment envelope
figure
hold on
plot(x, M_env_1)
xlabel("x along beam")
ylabel("Max bending moment")


% plot shear force envelope
figure 
hold on
plot(x, V_env_1)
xlabel("x along beam")
ylabel("Max shear force")




%[appendix]{"version":"1.0"}
%---
%[metadata:view]
%   data: {"layout":"onright"}
%---
