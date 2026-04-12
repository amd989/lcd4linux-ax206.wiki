# Plugins

The [Evaluator](Evaluator) can be extended with additional 'functions', these extensions are called 'Plugins'. Every plugin provides at least one function. There may be additional functions provided by the display driver, you'll find this information in the [driver documentation](Displays).

If a plugin provides only one function, the function is named like the plugin itself. If it provides more functions, every function has a prefix 'plugin_name::'. This is necessary to allow auto-loading in the future (at the moment, all plugins are linked statically to the executable. Someday in the future, we will support dynamic on-demand loading of plugins).

- **[APM plugin](plugin_apm)**
- **[Asterisk plugin](plugin_asterisk)**
- **[Config plugin](plugin_cfg)**
- **[:proc:cpuinfo plugin](plugin_cpuinfo)**
- **[:proc:diskstats plugin](plugin_diskstats)**
- **[DVB plugin](plugin_dvb)**
- **[exec (external command) plugin](plugin_exec)**
- **[FIFO plugin](plugin_fifo)**
- **[file reading plugin](plugin_file)**
- **[GPS (NMEA) plugin](plugin_gps)**
- **[hddtemp (hard disk temperature)](plugin_hddtemp)**
- **[HUAWEI plugin](plugin_huawei)**
- **[I2C sensors plugin](plugin_i2c_sensors)**
- **[iconv (charset converter) plugin](plugin_iconv)**
- **[ISDN Monitor (imon) plugin](plugin_imon)**
- **[ISDN plugin](plugin_isdn)**
- **[KVV plugin](plugin_kvv)**
- **[:proc:loadavg plugin](plugin_loadavg)**
- **[mathematical functions plugin](plugin_math)**
- **[:proc:meminfo plugin](plugin_meminfo)**
- **[MPd plugin](plugin_mpd)**
- **[MPRIS plugin](plugin_mpris_dbus)**
- **[MQTT plugin](plugin_mqtt)**
- **[MySQL plugin](plugin_mysql)**
- **[:proc:net:dev plugin](plugin_netdev)**
- **[netinfo plugin](plugin_netinfo)**
- **[POP plugin](plugin_pop3)**
- **[PPP plugin](plugin_ppp)**
- **[:proc:stat plugin](plugin_proc_stat)**
- **[Python plugin](plugin_python)**
- **[Qnaplog plugin](plugin_qnaplog)**
- **[RasPi plugin](plugin_raspi)**
- **[Example plugin](plugin_sample)**
- **[SETI plugin](plugin_seti)**
- **[statfs plugin](plugin_statfs)**
- **[string functions plugin](plugin_string)**
- **[Test plugin](plugin_test)**
- **[Time plugin](plugin_time)**
- **[uname plugin](plugin_uname)**
- **[uptime plugin](plugin_uptime)**
- **[WLAN plugin](plugin_wireless)**
- **[XMMS plugin](plugin_xmms)**

- **[How to write new plugins](plugin_howto)**

---
