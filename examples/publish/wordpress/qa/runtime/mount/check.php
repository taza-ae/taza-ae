<?php
define( 'WP_ADMIN', true );
define( 'WP_HTTP_BLOCK_EXTERNAL', false );
define( 'DISABLE_WP_CRON', true );
require '/wordpress/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
wp_set_current_user( 1 );
define( "QA_RESULT", "/qa/pcp.log" );
function note( $s ) { file_put_contents( QA_RESULT, $s . "\n", FILE_APPEND ); }
function expect( $v, $context ) {
 if (is_wp_error($v)) $context .= ' '.$v->get_error_message();
 if (!$v || is_wp_error($v)) { note('FAIL '.$context);throw new RuntimeException( $context ); }
}
file_put_contents( QA_RESULT, 'WordPress '.get_bloginfo('version').' PHP '.PHP_VERSION."\n" );
expect(WP_Filesystem(),'FS');
expect(unzip_file('/qa/taza-index-charts-wordpress-org.zip',WP_PLUGIN_DIR.'/'),'unzip');
$p='taza-index-charts/taza-index-charts.php';
expect(file_exists(WP_PLUGIN_DIR.'/'.$p),'file');
expect(unzip_file('/qa/plugin-check.zip',WP_PLUGIN_DIR.'/'),'checker unzip');
require WP_PLUGIN_DIR.'/plugin-check/plugin.php';
$_SERVER['argv']=array('wp','plugin','check','taza-index-charts');
try{
 $r=new WordPress\Plugin_Check\Checker\CLI_Runner();
 $r->set_plugin($p);$r->set_slug('taza-index-charts');
 $r->set_categories(array());
 $r->set_check_slugs(array());
 $r->set_experimental_flag(false);
 $z=$r->run();
 note('ERRORS '.$z->get_error_count().' WARNINGS '.$z->get_warning_count());
 file_put_contents('/qa/pcp.json',json_encode(array('errors'=>$z->get_errors(),'warnings'=>$z->get_warnings()),JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES));
} catch(Throwable $e) { note($e->getMessage()."\n".$e->getTraceAsString());}
