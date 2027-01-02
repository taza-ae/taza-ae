<?php
if(!defined('DIST')) define('DIST','direct');
$taza_qa_archive = DIST==='direct'?'taza-index-charts.zip':'taza-index-charts-wordpress-org.zip';
define( 'WP_ADMIN', true );
define( 'WP_HTTP_BLOCK_EXTERNAL', true );
define( 'DISABLE_WP_CRON', true );
require '/wordpress/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
wp_set_current_user( 1 );
define( 'QA_RESULT', '/qa/'.DIST.'-results-' . get_bloginfo('version') . '-php' . PHP_VERSION . '.log' );
function note( $s ) { file_put_contents( QA_RESULT, $s . "\n", FILE_APPEND ); }
function expect( $v, $context ) {
 if (is_wp_error($v)) $context .= ' '.$v->get_error_message();
 if (!$v || is_wp_error($v)) { note('FAIL '.$context);throw new RuntimeException( $context ); }
}
file_put_contents( QA_RESULT, 'WordPress '.get_bloginfo('version').' PHP '.PHP_VERSION."\n" );
expect(WP_Filesystem(),'FS');
expect(unzip_file('/qa/'.$taza_qa_archive,WP_PLUGIN_DIR.'/'),'unzip');
$p='taza-index-charts/taza-index-charts.php';
expect(file_exists(WP_PLUGIN_DIR.'/'.$p),'file');
$plugins=get_plugins();expect(isset($plugins[$p])&&$plugins[$p]['Version']==='1.0.1','discover');
$result=activate_plugin($p);if(is_wp_error($result))expect($result,'activate');
expect(is_plugin_active($p),'active');
expect(('direct'===DIST)===(!empty($plugins[$p]['UpdateURI'])),'Update URI');
note('PASS ZIP installation, discovery and activation');
do_action('init');
expect(shortcode_exists('taza_index'),'registered');
require '/qa/tests.php';
