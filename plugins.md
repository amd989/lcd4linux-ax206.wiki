# Plugins

The [Evaluator](Evaluator.md) can be extended with additional 'functions', these extensions are called 'Plugins'. Every plugin provides at least one function. There may be additional functions provided by the display driver, you'll find this information in the [driver documentation](Displays.md).

If a plugin provides only one function, the function is named like the plugin itself. If it provides more functions, every function has a prefix 'plugin_name::'. This is necessary to allow auto-loading in the future (at the moment, all plugins are linked statically to the executable. Someday in the future, we will support dynamic on-demand loading of plugins).

- **[APM plugin](plugin_apm.md)**
- **[Asterisk plugin](plugin_asterisk.md)**
- **[Config plugin](plugin_cfg.md)**
- **[:proc:cpuinfo plugin](plugin_cpuinfo.md)**
- **[:proc:diskstats plugin](plugin_diskstats.md)**
- **[DVB plugin](plugin_dvb.md)**
- **[exec (external command) plugin](plugin_exec.md)**
- **[FIFO plugin](plugin_fifo.md)**
- **[file reading plugin](plugin_file.md)**
- **[GPS (NMEA) plugin](plugin_gps.md)**
- **[hddtemp (hard disk temperature)](plugin_hddtemp.md)**
- **[HUAWEI plugin](plugin_huawei.md)**
- **[I2C sensors plugin](plugin_i2c_sensors.md)**
- **[iconv (charset converter) plugin](plugin_iconv.md)**
- **[ISDN Monitor (imon) plugin](plugin_imon.md)**
- **[ISDN plugin](plugin_isdn.md)**
- **[KVV plugin](plugin_kvv.md)**
- **[:proc:loadavg plugin](plugin_loadavg.md)**
- **[mathematical functions plugin](plugin_math.md)**
- **[:proc:meminfo plugin](plugin_meminfo.md)**
- **[MPd plugin](plugin_mpd.md)**
- **[MPRIS plugin](plugin_mpris_dbus.md)**
- **[MySQL plugin](plugin_mysql.md)**
- **[:proc:net:dev plugin](plugin_netdev.md)**
- **[netinfo plugin](plugin_netinfo.md)**
- **[POP plugin](plugin_pop3.md)**
- **[PPP plugin](plugin_ppp.md)**
- **[:proc:stat plugin](plugin_proc_stat.md)**
- **[Python plugin](plugin_python.md)**
- **[Qnaplog plugin](plugin_qnaplog.md)**
- **[RasPi plugin](plugin_raspi.md)**
- **[Example plugin](plugin_sample.md)**
- **[SETI plugin](plugin_seti.md)**
- **[statfs plugin](plugin_statfs.md)**
- **[string functions plugin](plugin_string.md)**
- **[Test plugin](plugin_test.md)**
- **[Time plugin](plugin_time.md)**
- **[uname plugin](plugin_uname.md)**
- **[uptime plugin](plugin_uptime.md)**
- **[WLAN plugin](plugin_wireless.md)**
- **[XMMS plugin](plugin_xmms.md)**

- **[How to write new plugins](plugin_howto.md)**

---
